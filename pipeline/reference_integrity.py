"""Detect historical ID ambiguity without rewriting archival deliverables."""
import argparse
import json
from pathlib import Path


def validate(manifests):
    seen, conflicts = {}, []
    for version, path in manifests:
        for line in Path(path).read_text().splitlines():
            if not line.strip(): continue
            row=json.loads(line)
            did=row.get('document_id'); sha=row.get('sha256')
            if not did or not sha: continue
            if did in seen and seen[did]['sha256'] != sha:
                conflicts.append({'document_id':did,'first':seen[did],
                                  'second':{'version':version,'sha256':sha}})
            else:
                seen[did]={'version':version,'sha256':sha}
    return conflicts


def resolve(rows, document_id, *, version=None, sha256=None):
    found=[r for r in rows if r['document_id']==document_id
           and (version is None or r['version']==version)
           and (sha256 is None or r['sha256']==sha256)]
    if not found or len({(r['version'],r['sha256']) for r in found}) != 1:
        raise ValueError('missing or ambiguous source reference; require version and hash')
    return found[0]


if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('manifests',nargs='+',help='VERSION=PATH')
    args=ap.parse_args(); conflicts=validate(x.split('=',1) for x in args.manifests)
    print(json.dumps({'conflicts':conflicts},indent=2))
    raise SystemExit(bool(conflicts))
