"""Bounded atomic legacy downloader. The scheduled worker uses unattended.http instead."""
import concurrent.futures as cf
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import threading
import time
import urllib.request

class Downloader:
    def __init__(self, workers=2, retries=4, min_bytes=500, manifest_path=None, ua='ClaimEngine-dl/2'):
        self.workers=workers; self.retries=retries; self.min_bytes=min_bytes; self.ua=ua
        self.manifest_path=manifest_path; self._lock=threading.Lock()
        self.done={}; self.failures=[]; self.max_bytes=32*1024*1024
        if manifest_path and os.path.exists(manifest_path):
            with open(manifest_path,encoding='utf-8') as f:
                for line in f:
                    try:
                        r=json.loads(line); self.done[r['url']]=r
                    except (ValueError,KeyError): continue

    def _one(self,url,dest):
        dest=Path(dest); dest.parent.mkdir(parents=True,exist_ok=True)
        with self._lock: previous=self.done.get(url)
        if previous and dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest()==previous.get('sha256'):
            return previous
        for attempt in range(self.retries):
            tmp=None
            try:
                start=time.time(); digest=hashlib.sha256(); count=0
                req=urllib.request.Request(url,headers={'User-Agent':self.ua})
                with urllib.request.urlopen(req,timeout=60) as response:
                    size=response.headers.get('Content-Length')
                    if size and int(size)>self.max_bytes: raise ValueError('oversize')
                    with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as f:
                        tmp=Path(f.name)
                        while True:
                            chunk=response.read(min(65536,self.max_bytes-count+1))
                            if not chunk: break
                            if count==0 and not chunk.startswith(b'%PDF-'): raise ValueError('not PDF')
                            count+=len(chunk)
                            if count>self.max_bytes: raise ValueError('oversize')
                            f.write(chunk); digest.update(chunk)
                        f.flush(); os.fsync(f.fileno())
                    if count<self.min_bytes or (size and count!=int(size)): raise ValueError('truncated')
                sha=digest.hexdigest()
                with self._lock:
                    duplicate=any(r.get('sha256')==sha for r in self.done.values())
                    # Always materialize the requested destination, even for duplicate content.
                    os.replace(tmp,dest); tmp=None
                    rec={'url':url,'dest':str(dest),'bytes':count,'sha256':sha,'dedup':duplicate,'sec':round(time.time()-start,2)}
                    self.done[url]=rec
                    if self.manifest_path:
                        with open(self.manifest_path,'a',encoding='utf-8') as f:
                            f.write(json.dumps(rec)+'\n'); f.flush(); os.fsync(f.fileno())
                    return rec
            except Exception:
                if tmp: tmp.unlink(missing_ok=True)
                if attempt==self.retries-1:
                    with self._lock: self.failures.append({'url':url,'error':'download_failed'})
                    return None
                time.sleep(2**attempt)

    def fetch_many(self,pairs):
        self.failures=[]; start=time.time()
        with cf.ThreadPoolExecutor(max_workers=self.workers) as ex:
            out=[r for r in ex.map(lambda pair:self._one(*pair),pairs) if r]
        total=sum(r['bytes'] for r in out); elapsed=time.time()-start
        return {'downloaded':sum(not r.get('dedup') for r in out),'deduped':sum(bool(r.get('dedup')) for r in out),
                'failures':len(self.failures),'bytes':total,'seconds':round(elapsed,2),
                'MBps':round(total/1e6/max(elapsed,.01),2),'records':out}
