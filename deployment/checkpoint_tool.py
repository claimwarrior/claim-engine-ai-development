"""Offline initialization/restore. Does not contact AWS or acquire data."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pipeline.unattended.state import State, single_worker


def restore(source, manifest, destination):
    source,destination=Path(source),Path(destination)
    if destination.exists(): raise ValueError('refuse to overwrite existing state')
    m=json.loads(Path(manifest).read_text())
    if m['schema_version']!=2 or hashlib.sha256(source.read_bytes()).hexdigest()!=m['sha256']:
        raise ValueError('checkpoint checksum/schema mismatch')
    with sqlite3.connect('file:'+str(source.resolve())+'?mode=ro',uri=True) as db:
        if db.execute('PRAGMA integrity_check').fetchone()[0]!='ok': raise ValueError('corrupt checkpoint')
        if not {'documents','requests','runs','pages'}.issubset({r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}):
            raise ValueError('unsupported checkpoint schema')
    destination.parent.mkdir(parents=True,exist_ok=True)
    tmp=destination.with_suffix('.restore')
    shutil.copyfile(source,tmp)
    with tmp.open('rb') as f: os.fsync(f.fileno())
    os.replace(tmp,destination)


if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('action',choices=['initialize','restore'])
    ap.add_argument('--state',required=True); ap.add_argument('--source'); ap.add_argument('--manifest')
    a=ap.parse_args(); dest=Path(a.state); dest.parent.mkdir(parents=True,exist_ok=True)
    with single_worker(dest.parent/'worker.lock'):
        if a.action=='initialize':
            if dest.exists(): raise ValueError('state already exists')
            s=State(dest); s.close()
        else: restore(a.source,a.manifest,dest)
