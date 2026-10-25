"""Bounded-memory bulk docket discovery and SQLite queue replenishment: zero REST calls.

Input is a complete local CourtListener bulk dockets CSV.bz2. Original PDFs are
not required. This creates metadata leads, never evidence-qualified case counts.
"""
import argparse
import bz2
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import time

NOS=re.compile(r'^\s*110\b|insurance',re.I)
CARRIER=re.compile(r'\b(?:insurance|mutual|casualty|assurance|underwriters|lloyd|indemnity)\b',re.I)
PROPERTY=re.compile(r'\b(?:roof|hail|wind|hurricane|water|flood|property damage|dwelling|homeowners?)\b',re.I)


def candidate(row,snapshot):
    did=str(row.get('id') or '');pacer=str(row.get('pacer_case_id') or '')
    if not did.isdigit() or not pacer.isdigit():return None
    name=row.get('case_name') or row.get('case_name_full') or ''
    nos=row.get('nature_of_suit') or '';cause=row.get('cause') or ''
    signals=[]
    if NOS.search(nos):signals.append('NOS_INSURANCE')
    if CARRIER.search(name):signals.append('CARRIER_PARTY')
    if 'insurance' in cause.lower():signals.append('CAUSE_INSURANCE')
    if not signals:return None
    property_signal=bool(PROPERTY.search(name))
    return {'docket_id':did,'pacer_case_id':pacer,'case_name':name[:300],
        'court':row.get('court_id') or row.get('court') or '',
        'nature_of_suit':nos[:80],'cause':cause[:200],'insurance_signals':signals,
        'likely_loss_type':'unknown_needs_documents','property_signal':property_signal,
        'recap_resolvable':True,'document_availability':'UNVERIFIED',
        'qualification':'BULK_METADATA_LEAD_NOT_EVIDENCE_VERIFIED','bulk_snapshot_sha256':snapshot,
        'metadata_rank':len(signals)+10*property_signal+3*('NOS_INSURANCE' in signals)}


def file_hash(path):
    digest=hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()


def ingest(source,pool,*,batch_rows=5000,max_rows=None,tick=lambda status:None):
    """Resume committed rows from a pinned complete compressed snapshot.

    Resume scans/decompresses the prefix again, but never keeps it or the full
    candidate corpus in memory. Progress and candidates commit in the same batch.
    Truncation/parser failure raises and never marks the census complete.
    """
    if type(batch_rows) is not int or batch_rows<1:raise ValueError('positive batch size required')
    source=Path(source);pool=Path(pool);pool.parent.mkdir(parents=True,exist_ok=True)
    snapshot=file_hash(source);db=sqlite3.connect(pool)
    db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA synchronous=FULL')
    db.executescript('''CREATE TABLE IF NOT EXISTS pool_candidates(
        id TEXT PRIMARY KEY,payload TEXT NOT NULL,score INTEGER NOT NULL,snapshot TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS pool_rank ON pool_candidates(score DESC,id);
        CREATE TABLE IF NOT EXISTS scans(snapshot TEXT PRIMARY KEY,rows INTEGER NOT NULL,
            complete INTEGER NOT NULL DEFAULT 0,updated REAL NOT NULL);''')
    row=db.execute('SELECT rows,complete FROM scans WHERE snapshot=?',(snapshot,)).fetchone()
    committed=row[0] if row else 0
    if row and row[1]:
        total=db.execute('SELECT count(*) FROM pool_candidates').fetchone()[0];db.close()
        return {'snapshot':snapshot,'rows':committed,'metadata_leads':total,'complete':True,'rest_calls':0}
    processed=committed;batch=[];since_commit=0;complete=False
    def commit():
        nonlocal since_commit
        with db:
            db.executemany('INSERT OR IGNORE INTO pool_candidates VALUES (?,?,?,?)',batch)
            db.execute('INSERT OR REPLACE INTO scans VALUES (?,?,?,?)',(snapshot,processed,0,time.time()))
        batch.clear();since_commit=0
        tick({'rows':processed,'complete':False,'rest_calls':0})
    try:
        csv.field_size_limit(2*1024*1024)
        with bz2.open(source,'rt',encoding='utf-8',errors='strict',newline='') as handle:
            reader=csv.DictReader(handle)
            if not {'id','pacer_case_id','nature_of_suit'}.issubset(reader.fieldnames or []):
                raise ValueError('not the expected bulk dockets schema')
            for index,record in enumerate(reader,1):
                if index<=committed:continue
                if max_rows is not None and processed-committed>=max_rows:break
                lead=candidate(record,snapshot)
                if lead:batch.append((lead['docket_id'],json.dumps(lead),lead['metadata_rank'],snapshot))
                processed=index;since_commit+=1
                if since_commit>=batch_rows:commit()
            else:complete=True
        if since_commit:commit()
        with db:db.execute('INSERT OR REPLACE INTO scans VALUES (?,?,?,?)',(snapshot,processed,int(complete),time.time()))
        return {'snapshot':snapshot,'rows':processed,'metadata_leads':db.execute('SELECT count(*) FROM pool_candidates').fetchone()[0],
                'complete':complete,'rest_calls':0}
    finally:db.close()


def replenish(state,pool,*,pending_target=500):
    """Bound the working set; preserve all prior accepted/rejected/in-progress IDs."""
    if type(pending_target) is not int or not 1<=pending_target<=5000:raise ValueError('invalid working-set target')
    existing=state.db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving')").fetchone()[0]
    take=max(0,pending_target-existing)
    if not take:return 0
    pool=Path(pool).resolve()
    if not pool.is_file():raise ValueError('bulk pool missing; run complete/bounded bulk ingestion first')
    state.db.execute('ATTACH DATABASE ? AS bulk_source',(pool.as_uri()+'?mode=ro',))
    try:
        before=state.db.total_changes
        with state.db:
            state.db.execute('''INSERT OR IGNORE INTO candidates(id,payload,status,error)
                SELECT p.id,p.payload,'pending',NULL FROM bulk_source.pool_candidates p
                WHERE NOT EXISTS (SELECT 1 FROM candidates c WHERE c.id=p.id)
                ORDER BY p.score DESC,p.id LIMIT ?''',(take,))
        return state.db.total_changes-before
    finally:state.db.execute('DETACH DATABASE bulk_source')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--source',required=True)
    parser.add_argument('--pool',required=True);parser.add_argument('--max-rows',type=int)
    a=parser.parse_args();print(json.dumps(ingest(a.source,a.pool,max_rows=a.max_rows),indent=2))
