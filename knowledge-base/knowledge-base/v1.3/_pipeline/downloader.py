# -*- coding: utf-8 -*-
"""High-speed document downloader (reusable). Concurrent downloads with configurable workers, retry +
exponential backoff, SHA-256 dedup, per-file checkpoints (skip already-done), integrity size check,
and failure logging. Downloads come from free static storage (storage.courtlistener.com), which is NOT
rate-limited; concurrency is the throughput lever. Resumable: a manifest records every completed file."""
import os, time, hashlib, json, threading, urllib.request, concurrent.futures as cf
class Downloader:
    def __init__(self, workers=8, retries=4, min_bytes=500, manifest_path=None, ua='ClaimEngine-dl/1.0'):
        self.workers=workers; self.retries=retries; self.min_bytes=min_bytes; self.ua=ua
        self.manifest_path=manifest_path; self._lock=threading.Lock()
        self.done={}; self.sha_seen=set(); self.failures=[]
        if manifest_path and os.path.exists(manifest_path):
            for l in open(manifest_path,encoding='utf-8'):
                try:
                    r=json.loads(l); self.done[r['url']]=r
                    if r.get('sha256'): self.sha_seen.add(r['sha256'])
                except Exception: pass
    def _one(self, url, dest):
        if url in self.done and os.path.exists(dest): return self.done[url]   # checkpoint skip
        os.makedirs(os.path.dirname(dest),exist_ok=True)
        for a in range(self.retries):
            try:
                req=urllib.request.Request(url,headers={'User-Agent':self.ua})
                t=time.time()
                with urllib.request.urlopen(req,timeout=180) as r: data=r.read()
                if len(data)<self.min_bytes: raise IOError('too small %d'%len(data))
                sha=hashlib.sha256(data).hexdigest()
                with self._lock:
                    if sha in self.sha_seen:   # content-level dedup
                        rec={'url':url,'dest':dest,'bytes':len(data),'sha256':sha,'dedup':True,'sec':round(time.time()-t,2)}
                        self._record(rec); return rec
                    self.sha_seen.add(sha)
                open(dest,'wb').write(data)
                rec={'url':url,'dest':dest,'bytes':len(data),'sha256':sha,'dedup':False,'sec':round(time.time()-t,2)}
                with self._lock: self._record(rec)
                return rec
            except Exception as e:
                if a==self.retries-1:
                    f={'url':url,'dest':dest,'error':str(e)}
                    with self._lock: self.failures.append(f)
                    return None
                time.sleep(2**a)   # exponential backoff
    def _record(self, rec):
        self.done[rec['url']]=rec
        if self.manifest_path: open(self.manifest_path,'a',encoding='utf-8').write(json.dumps(rec,ensure_ascii=False)+'\n')
    def fetch_many(self, pairs):
        """pairs: list of (url, dest). Returns list of records. Concurrent."""
        out=[]; t0=time.time(); tot=0
        with cf.ThreadPoolExecutor(max_workers=self.workers) as ex:
            futs={ex.submit(self._one,u,d):(u,d) for u,d in pairs}
            for fut in cf.as_completed(futs):
                r=fut.result()
                if r: out.append(r); tot+=r.get('bytes',0) if not r.get('dedup') else 0
        dt=time.time()-t0
        return {'downloaded':len([r for r in out if not r.get('dedup')]),'deduped':len([r for r in out if r.get('dedup')]),
                'failures':len(self.failures),'bytes':tot,'seconds':round(dt,2),'MBps':round(tot/1e6/max(dt,.01),2),'records':out}
if __name__=='__main__':
    import sys
    # quick self-test throughput on a few known docs
    pairs=[(l.split()[0],l.split()[1]) for l in open(sys.argv[1]) ] if len(sys.argv)>1 else []
    dl=Downloader(workers=int(sys.argv[2]) if len(sys.argv)>2 else 8, manifest_path=sys.argv[3] if len(sys.argv)>3 else None)
    print(json.dumps({k:v for k,v in dl.fetch_many(pairs).items() if k!='records'}))
