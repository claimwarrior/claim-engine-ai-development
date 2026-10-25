"""Resumable bounded-memory fetch of the documented public docket snapshot.

This uses public S3 HTTPS, not the CourtListener REST API. No credentials or
CourtListener token are sent. It is never run on import or by the pilot service.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import urllib.request
from .http import NoRedirect
from .state import atomic_json,single_worker
from .bulk_pool import file_hash


def fetch(url,destination,*,maximum=8*1024**3,reserve=2*1024**3,opener=None):
    from urllib.parse import urlsplit
    u=urlsplit(url)
    if (u.scheme!='https' or u.hostname!='com-courtlistener-storage.s3.amazonaws.com'
        or u.username or u.password or u.port not in (None,443) or u.query or u.fragment
        or not re.fullmatch(r'/bulk-data/dockets-\d{4}-\d{2}-\d{2}\.csv\.bz2',u.path)):
        raise ValueError('only the documented public S3 dockets snapshot is allowed')
    target=Path(destination);target.parent.mkdir(parents=True,exist_ok=True)
    with single_worker(str(target)+'.lock'):
        return _fetch(url,target,maximum,reserve,opener or urllib.request.build_opener(NoRedirect()).open)


def _fetch(url,target,maximum,reserve,opener):
    meta=Path(str(target)+'.download.json');part=Path(str(target)+'.part')
    with opener(urllib.request.Request(url,method='HEAD'),timeout=60) as response:
        size=int(response.headers.get('Content-Length','0'));etag=response.headers.get('ETag')
    if not 0<size<=maximum or not etag:raise ValueError('snapshot size/ETag unavailable or beyond approved size')
    prior=json.loads(meta.read_text()) if meta.exists() else None
    identity={'url':url,'bytes':size,'etag':etag}
    if prior and any(prior.get(k)!=v for k,v in identity.items()):
        raise ValueError('snapshot changed; use a separate destination instead of mixing versions')
    if target.exists():
        if not prior or not prior.get('sha256') or target.stat().st_size!=size or file_hash(target)!=prior['sha256']:
            raise ValueError('existing snapshot is not verified; refusing to replace it')
        return prior
    offset=part.stat().st_size if part.exists() else 0
    if offset and not prior:raise ValueError('partial file lacks its identity checkpoint')
    if offset>size:raise ValueError('partial file exceeds snapshot size')
    if shutil.disk_usage(target.parent).free < size-offset+reserve:
        raise ValueError('insufficient disk space for snapshot plus reserve')
    atomic_json(meta,identity)
    if offset<size:
        headers={'If-Match':etag,'User-Agent':'ClaimEngine-bulk/2'}
        if offset:headers['Range']=f'bytes={offset}-'
        with opener(urllib.request.Request(url,headers=headers),timeout=120) as response:
            status=getattr(response,'status',None)
            if offset:
                content_range=response.headers.get('Content-Range','')
                match=re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',content_range)
                if status!=206 or not match or int(match[1])!=offset or int(match[3])!=size or int(match[2])!=size-1:
                    raise ValueError('server did not honor snapshot resume range')
            elif status!=200:raise ValueError('unexpected full snapshot response')
            count=offset
            with part.open('ab' if offset else 'wb') as handle:
                while True:
                    chunk=response.read(min(1024*1024,size-count+1))
                    if not chunk:break
                    count+=len(chunk)
                    if count>size:raise ValueError('snapshot response exceeded declared length')
                    handle.write(chunk)
                handle.flush();os.fsync(handle.fileno())
            if count!=size:raise ValueError('snapshot truncated; resumable prefix retained')
    result=identity|{'sha256':file_hash(part),'rest_calls':0}
    os.replace(part,target);atomic_json(meta,result)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--url',required=True)
    parser.add_argument('--destination',required=True);a=parser.parse_args()
    print(json.dumps(fetch(a.url,a.destination),indent=2))
