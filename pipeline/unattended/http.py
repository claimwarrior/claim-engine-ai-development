"""Restricted HTTP client. Never logs URLs with credentials or exception bodies."""
import email.utils
import hashlib
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request
from .state import LimitReached


class AuthenticationFailure(Exception):
    pass


class RemoteFailure(Exception):
    pass


def validate_url(url, hosts):
    u = urllib.parse.urlsplit(url)
    if u.scheme != 'https' or u.hostname not in hosts or u.username or u.password or u.port not in (None, 443):
        raise RemoteFailure('unapproved destination')
    return url


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RemoteFailure('redirect requires destination review')


def retry_after(value, now):
    try:
        return max(0, float(value))
    except (ValueError, TypeError):
        try:
            return max(0, email.utils.parsedate_to_datetime(value).timestamp()-now)
        except (ValueError, TypeError):
            return 60


class Client:
    def __init__(self, state, token, deadline, limits=(4, 40, 100), opener=None,
                 clock=time.time, sleep=time.sleep, verify_remote=False, tick=lambda: None):
        self.state, self._token, self.deadline = state, token, deadline
        self.limits, self.clock, self.sleep = limits, clock, sleep
        self.verify_remote=verify_remote
        self.tick=tick
        self.opener = opener or urllib.request.build_opener(NoRedirect()).open

    def pause(self, seconds):
        until=self.clock()+seconds
        while self.clock()<until:
            self.sleep(min(30,until-self.clock()))
            self.tick()

    def json(self, url):
        validate_url(url, {'www.courtlistener.com'})
        for attempt in range(6):
            if self.clock() >= self.deadline:
                raise LimitReached('request deadline')
            blocked = max(self.state.setting('blocked_until', 0),
                          self.state.setting('quota_recheck_at', 0))
            if blocked > self.clock():
                raise LimitReached('server retry delay persists across runs')
            delay=self.state.request_delay(self.limits)
            if self.clock()+delay>=self.deadline:
                raise LimitReached('quota wait exceeds acquisition window')
            if delay: self.pause(delay)
            if self.verify_remote and not urllib.parse.urlsplit(url).path.endswith('/api-usage/'):
                cached=self.state.setting('account_usage_cache',{})
                fresh=(isinstance(cached,dict) and type(cached.get('allowance')) is int
                       and cached['allowance']>0 and 0<=self.clock()-cached.get('checked_at',0)<60)
                if not fresh:
                    usage=self.json('https://www.courtlistener.com/api/rest/v4/api-usage/')
                    rows=[r for r in usage.get('current_usage',[]) if r.get('scope')=='user']
                    if not rows: raise RemoteFailure('current account quota unavailable')
                    for r in rows:
                        if type(r.get('remaining')) is not int or type(r.get('limit')) is not int:
                            raise RemoteFailure('invalid account quota schema')
                        if r.get('blocked') or r['limit']<=0 or r['remaining']<=0:
                            self.state.put_setting('quota_recheck_at', self.clock()+300)
                            raise LimitReached('shared account quota exhausted')
                        if r.get('window_seconds') not in (60,3600,86400):
                            raise RemoteFailure('unsupported account quota window')
                    cached={'checked_at':self.clock(),'allowance':min(r['remaining'] for r in rows)}
                # Reserve cached allowance before sending; failed local reservations also
                # consume it conservatively. Refresh at most 60 seconds later, or sooner
                # if this allowance is used. 429 and Retry-After override the cache.
                cached['allowance']-=1
                self.state.put_setting('account_usage_cache',cached)
                # The shared account can change concurrently; 429 handling remains authoritative.
                self.state.put_setting('quota_recheck_at', 0)
            if self.clock() >= self.deadline:
                raise LimitReached('request deadline after quota verification')
            self.state.reserve_request(self.limits)
            req = urllib.request.Request(url, headers={'Authorization': 'Token '+self._token,
                                                      'User-Agent': 'ClaimEngine-review/2'})
            try:
                with self.opener(req, timeout=min(90, max(1, self.deadline-self.clock()))) as r:
                    data = r.read(8*1024*1024+1)
                    if len(data) > 8*1024*1024:
                        raise RemoteFailure('API response too large')
                    return json.loads(data)
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise AuthenticationFailure('CourtListener authentication rejected') from None
                if e.code == 429:
                    delay = retry_after(e.headers.get('Retry-After'), self.clock())
                    self.state.put_setting('blocked_until', self.clock()+delay)
                elif e.code in (500, 502, 503, 504):
                    delay = min(60, 2**attempt)
                else:
                    raise RemoteFailure('CourtListener HTTP '+str(e.code)) from None
            except (urllib.error.URLError, TimeoutError, OSError):
                delay = min(60, 2**attempt)
            if attempt == 5:
                raise RemoteFailure('CourtListener retry limit')
            if self.clock()+delay >= self.deadline:
                raise LimitReached('retry exceeds run deadline')
            self.pause(delay)
        raise RemoteFailure('unreachable retry exhaustion')

    def document_pages(self, docket, start_url=None, maximum_pages=100):
        url = start_url or ('https://www.courtlistener.com/api/rest/v4/recap-documents/?'+urllib.parse.urlencode(
            {'docket_entry__docket': docket, 'is_available': 'true', 'page_size': 60}))
        seen = set()
        while url:
            validate_url(url, {'www.courtlistener.com'})
            if not urllib.parse.urlsplit(url).path.startswith('/api/rest/v4/recap-documents/'):
                raise RemoteFailure('invalid pagination path')
            if url in seen or len(seen) >= maximum_pages:
                raise RemoteFailure('pagination cycle or page limit')
            seen.add(url)
            data = self.json(url)
            if not isinstance(data, dict) or not isinstance(data.get('results'), list):
                raise RemoteFailure('invalid document list')
            nxt = data.get('next')
            nxt = urllib.parse.urljoin(url, nxt) if nxt else None
            if nxt:
                validate_url(nxt, {'www.courtlistener.com'})
                if not urllib.parse.urlsplit(nxt).path.startswith('/api/rest/v4/recap-documents/'):
                    raise RemoteFailure('invalid pagination path')
            yield data['results'], nxt
            url = nxt

    def documents(self, docket, maximum_pages=100):
        for docs, _ in self.document_pages(docket, maximum_pages=maximum_pages):
            yield from docs


def download(url, objects, state, deadline, maximum=32*1024*1024,
             daily_limit=2*1024**3, opener=None, clock=time.time):
    validate_url(url, {'storage.courtlistener.com'})
    state.reserve_download(maximum, daily_limit)
    root = Path(objects)
    root.mkdir(parents=True, exist_ok=True)
    tmp = root / 'download.part'
    digest, count = hashlib.sha256(), 0
    opener = opener or urllib.request.build_opener(NoRedirect()).open
    try:
        with opener(urllib.request.Request(url, headers={'User-Agent': 'ClaimEngine-review/2'}), timeout=60) as r:
            declared = r.headers.get('Content-Length')
            if declared and int(declared) > maximum:
                raise LimitReached('document size limit')
            with tmp.open('wb') as f:
                while True:
                    if clock() >= deadline:
                        raise LimitReached('download deadline')
                    chunk = r.read(min(65536, maximum-count+1))
                    if not chunk:
                        break
                    if count == 0 and not chunk.startswith(b'%PDF-'):
                        raise RemoteFailure('not a PDF')
                    count += len(chunk)
                    if count > maximum:
                        raise LimitReached('document size limit')
                    f.write(chunk)
                    digest.update(chunk)
                f.flush()
                os.fsync(f.fileno())
            if count < 5 or (declared and count != int(declared)):
                raise RemoteFailure('truncated download')
        sha = digest.hexdigest()
        dest = root / (sha+'.pdf')
        if dest.exists():
            if hashlib.sha256(dest.read_bytes()).hexdigest() != sha:
                raise RemoteFailure('existing content object corrupt')
            tmp.unlink()
        else:
            os.replace(tmp, dest)
        return sha, dest
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
