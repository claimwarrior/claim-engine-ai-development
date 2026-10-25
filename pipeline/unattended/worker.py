"""Explicitly enabled worker entrypoint. No network work on import or default invocation."""
import argparse
from datetime import datetime, time as daytime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time
from zoneinfo import ZoneInfo
from .http import Client, download, AuthenticationFailure, RemoteFailure, validate_url
from .reading import read_document
from .state import State, LimitReached, atomic_json, single_worker, stable_id
from ..hv_filter import HighValueFilter

ZONE = ZoneInfo('America/Los_Angeles')


def file_hash(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def window(now):
    local = now.astimezone(ZONE)
    if 6 <= local.hour < 22:
        raise LimitReached('outside approved operating window')
    day = local.date() if local.hour >= 22 else local.date()-timedelta(days=1)
    # UTC subtraction measures elapsed hours correctly across DST transitions.
    stop = datetime.combine(day+timedelta(days=1), daytime(6), ZONE).astimezone(timezone.utc)
    admit = datetime.combine(day+timedelta(days=1), daytime(5,30), ZONE).astimezone(timezone.utc)
    return day.isoformat(), stop.timestamp(), admit.timestamp()


def aws_json(*args):
    """AWS CLI uses the instance role; output remains in memory; errors are redacted."""
    result = subprocess.run(['aws', *args, '--region', 'us-east-2', '--output', 'json'],
                            capture_output=True, timeout=60)
    if result.returncode:
        raise RemoteFailure('AWS operation failed: '+args[0])
    return json.loads(result.stdout or '{}')


def upload(path, bucket, key):
    inventory=aws_json('s3api','list-object-versions','--bucket',bucket)
    used=sum(x['Size'] for x in inventory.get('Versions',[]))
    if used+Path(path).stat().st_size > 100*1024**3:
        raise LimitReached('S3 retained-version allocation exhausted')
    result = subprocess.run(['aws','s3api','put-object','--body',str(path),'--bucket',bucket,'--key',key,
                             '--region','us-east-2'], capture_output=True, timeout=90)
    if result.returncode:
        raise RemoteFailure('checkpoint upload failed')


def publish(state, root):
    """New immutable generation. Never overwrite the preceding successful publication."""
    rows = [json.loads(r['payload']) for r in state.db.execute("SELECT payload FROM documents WHERE status='complete' ORDER BY id")]
    generation = root/'generations'/stable_id('generation', rows)
    if generation.exists():
        atomic_json(root/'CURRENT.json', {'generation':generation.name})
        return
    stage = root/'generations'/'staging'
    if stage.exists(): shutil.rmtree(stage)
    stage.mkdir(parents=True, exist_ok=True)
    props = [p for r in rows for p in r['result']['propositions']]
    atomic_json(stage/'documents.json', rows)
    intel=stage/'intel'; intel.mkdir(exist_ok=True)
    with (intel/'evidence_propositions_v13.jsonl').open('w') as f:
        for p in props:
            f.write(json.dumps(p)+'\n')
        f.flush(); os.fsync(f.fileno())
    # Derivations remain provisional; no evidence-gate challenge is generated from regex stances.
    result = subprocess.run(['python3', str(Path(__file__).parents[1]/'v13_issues_rels.py'), str(stage)],
                            capture_output=True, timeout=120)
    if result.returncode:
        raise RemoteFailure('issue derivation failed')
    atomic_json(stage/'manifest.json', {'schema_version':2,'documents':len(rows),'propositions':len(props)})
    os.replace(stage, generation)
    atomic_json(root/'CURRENT.json', {'generation':generation.name})


def run(config, root, candidates, *, enabled=False, supervised_pilot_seconds=None,
        continuous_cycle_seconds=None):
    if not enabled or config.get('acquisition_enabled') is not True:
        raise ValueError('acquisition disabled: both reviewed config and explicit flag required')
    if not config.get('source_retention') or not config.get('notification_ready'):
        raise ValueError('notification and source-retention decisions pending')
    root=Path(root); root.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    if continuous_cycle_seconds is not None:
        if supervised_pilot_seconds is not None or config.get('continuous_enabled') is not True:
            raise ValueError('continuous operation requires separate enablement')
        if type(continuous_cycle_seconds) is not int or not 240 <= continuous_cycle_seconds <= 1800:
            raise ValueError('continuous cycle must be bounded to 240..1800 seconds')
        run_day='cycle-'+now.strftime('%Y%m%dT%H%M%S')+'-'+str(time.time_ns())
        stop=now.timestamp()+continuous_cycle_seconds
        admit=stop-180
    elif supervised_pilot_seconds is None:
        run_day, stop, admit = window(now)
    else:
        if config.get('supervised_pilot_approved') is not True:
            raise ValueError('supervised pilot approval required')
        if type(supervised_pilot_seconds) is not int or not 240 <= supervised_pilot_seconds <= 1800:
            raise ValueError('supervised pilot must be bounded to 240..1800 seconds')
        run_day = 'pilot-' + now.strftime('%Y%m%dT%H%M%SZ')
        stop = now.timestamp() + supervised_pilot_seconds
        admit = stop - 180
    deadline=min(stop, time.time()+8*3600)
    if not (root/'state.sqlite').exists():
        raise ValueError('state missing: explicitly initialize or restore verified checkpoint before starting')
    with single_worker(root/'worker.lock'):
        state=State(root/'state.sqlite')
        run_id=run_day
        previous=state.db.execute('SELECT status FROM runs WHERE id=?',(run_id,)).fetchone()
        backlog = state.db.execute("SELECT count(*) FROM documents WHERE status NOT IN ('complete','not_qualified')").fetchone()[0]
        pending = state.db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving')").fetchone()[0]
        if previous and previous[0]=='success' and not backlog and not pending:
            state.close(); return
        started=time.time(); last_backup=0
        counts={'accepted':state.setting('accepted:'+run_id,0),'downloaded':0,'fully_read':0,'partial':0,'failed':0}
        status='failed'
        report_ready=[False]
        acquisition_limited=False
        def checkpoint():
            nonlocal last_backup
            state.backup(root/'checkpoint.sqlite')
            heartbeat={'run_id':run_id,'heartbeat':time.time(),'status':status if status!='failed' else ('running' if not report_ready[0] else status),'counts':counts}
            atomic_json(root/'heartbeat.json',heartbeat)
            atomic_json(root/'checkpoint.json',{'sha256':file_hash(root/'checkpoint.sqlite'),'schema_version':2})
            upload(root/'checkpoint.sqlite',config['bucket'],'checkpoints/latest.sqlite')
            upload(root/'checkpoint.json',config['bucket'],'checkpoints/latest.json')
            upload(root/'heartbeat.json',config['bucket'],'control/heartbeat.json')
            last_backup=time.time()
        def interrupted(*_):
            raise LimitReached('shutdown requested')
        old={s:signal.signal(s,interrupted) for s in (signal.SIGTERM,signal.SIGINT)}
        try:
            with state.db:
                state.db.execute('INSERT OR REPLACE INTO runs VALUES (?,?,?,?,?)',(run_id,started,None,'running','{}'))
            # Fresh machine requires verified checkpoint restore before this invocation.
            with Path(candidates).open() as queue:
                state.seed(json.loads(line) for line in queue if line.strip())
            if config.get('bulk_pool_path'):
                from .bulk_pool import replenish
                replenish(state,config['bulk_pool_path'])
            secret=aws_json('secretsmanager','get-secret-value','--secret-id',config['courtlistener_secret_arn'])
            token=secret['SecretString']
            client=Client(state,token,admit,verify_remote=True,tick=lambda: checkpoint() if time.time()-last_backup>=240 else None)
            # Actual limits are operator-verified from CourtListener usage before enablement.
            # Missing verification fails closed, rather than assume the legacy 1,000/day tier.
            verified=config.get('verified_api_limits')
            if not verified or len(verified)!=3:
                raise ValueError('verified CourtListener limits required')
            requested=(4,40,100)
            if continuous_cycle_seconds is not None:
                limits=config.get('limits',{})
                requested=(limits.get('requests_per_minute',16),limits.get('requests_per_hour',200),
                           limits.get('requests_per_rolling_day',900))
                if any(type(x) is not int or x<1 for x in requested):
                    raise ValueError('invalid continuous request allocation')
                requested=tuple(min(x,cap) for x,cap in zip(requested,(16,200,900)))
            client.limits=tuple(min(a,b) for a,b in zip(requested,verified))
            checkpoint()
            for row in state.db.execute("SELECT * FROM candidates WHERE status IN ('pending','resolving')").fetchall():
                if time.time() >= admit or counts['accepted'] >= 20:
                    break
                if shutil.disk_usage(root).free < 2*1024**3:
                    raise LimitReached('disk reserve')
                # Shared authenticated quota includes every page and retry. Upsert per page so a
                # quota interruption does not lose already discovered document references.
                try:
                    payload=json.loads(row['payload'])
                    for docs,nxt in client.document_pages(row['id'],payload.get('_next_url')):
                        with state.db:
                            for doc in docs:
                                if not doc.get('id') or not doc.get('is_available') or not doc.get('filepath_local'):
                                    continue
                                url='https://storage.courtlistener.com/'+doc['filepath_local'].lstrip('/')
                                validate_url(url,{'storage.courtlistener.com'})
                                did=stable_id('CE-DOC-v2','courtlistener',str(doc['id']))
                                state.db.execute('INSERT OR IGNORE INTO documents(id,docket,url,payload) VALUES (?,?,?,?)',
                                                 (did,row['id'],url,json.dumps({'source_id':doc['id'],'description':doc.get('description') or ''})))
                            seen=payload.get('_seen_pages',[])
                            if nxt and (nxt in seen or len(seen)>=100): raise RemoteFailure('persistent pagination cycle/limit')
                            if nxt: seen.append(nxt)
                            payload['_seen_pages']=seen
                            payload['_next_url']=nxt
                            state.db.execute("UPDATE candidates SET status='resolving',payload=? WHERE id=?",(json.dumps(payload),row['id']))
                        if time.time()-last_backup>=240: checkpoint()
                    descriptions = [json.loads(d[0]).get('description','') for d in state.db.execute(
                        'SELECT payload FROM documents WHERE docket=?', (row['id'],))]
                    tier, score, signals = HighValueFilter().score_docket(descriptions)
                    accepted = tier in ('A', 'B')
                    with state.db:
                        payload.update(ranking_tier=tier, ranking_score=score, ranking_signals=signals,
                                       qualification='METADATA_RANKED_NOT_CONTENT_VERIFIED')
                        state.db.execute('UPDATE candidates SET status=?,payload=? WHERE id=?',
                                         ('accepted' if accepted else 'rejected', json.dumps(payload), row['id']))
                        if not accepted:
                            state.db.execute("UPDATE documents SET status='not_qualified' WHERE docket=? AND status='pending'", (row['id'],))
                        if accepted:
                            counts['accepted']+=1
                            state.db.execute('INSERT OR REPLACE INTO settings VALUES (?,?)',('accepted:'+run_id,json.dumps(counts['accepted'])))
                except LimitReached:
                    acquisition_limited=True
                    break
                except RemoteFailure:
                    with state.db:
                        state.db.execute("UPDATE candidates SET status='failed',error='resolution_failed' WHERE id=?",(row['id'],))
                    counts['failed']+=1
                    continue
            # Existing backlog is processed even when no new candidates are admitted.
            for row in state.db.execute("SELECT * FROM documents WHERE status NOT IN ('complete','not_qualified')").fetchall():
                if time.time()+180>=deadline:
                    acquisition_limited=True
                    break
                if shutil.disk_usage(root).free < 2*1024**3: raise LimitReached('disk reserve')
                try:
                    sha=row['sha']; path=root/'objects'/(str(sha)+'.pdf')
                    if not sha or not path.exists():
                        sha,path=download(row['url'],root/'objects',state,deadline)
                        counts['downloaded']+=1
                        with state.db:
                            state.db.execute('UPDATE documents SET sha=?,status=? WHERE id=?',(sha,'downloaded',row['id']))
                    if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
                        raise RemoteFailure('content hash mismatch')
                    row=state.db.execute('SELECT * FROM documents WHERE id=?',(row['id'],)).fetchone()
                    result=read_document(state,row,path,deadline, checkpoint=lambda: checkpoint() if time.time()-last_backup>=240 else None)
                    payload=json.loads(row['payload']); payload['result']=result
                    complete=result['processing_status']=='FULLY_READ'
                    with state.db:
                        state.db.execute('UPDATE documents SET payload=?,status=?,error=NULL WHERE id=?',
                                         (json.dumps(payload),'complete' if complete else 'partial',row['id']))
                    counts['fully_read' if complete else 'partial']+=1
                except LimitReached:
                    raise
                except Exception:
                    counts['failed']+=1
                    with state.db:
                        state.db.execute("UPDATE documents SET status='failed',error='processing_failed' WHERE id=?",(row['id'],))
                if time.time()-last_backup>=240: checkpoint()
            publish(state,root)
            if state.db.execute("SELECT count(*) FROM documents WHERE status NOT IN ('complete','not_qualified')").fetchone()[0]:
                acquisition_limited=True
            if state.db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving')").fetchone()[0]:
                acquisition_limited=True
            status=('limited' if acquisition_limited else 'success') if not counts['failed'] and not counts['partial'] else 'partial'
        except LimitReached:
            status='limited'
        except AuthenticationFailure:
            status='authentication_failed'
        except Exception:
            status='failed'  # Never include raw HTTP/secret/CLI exception text.
        finally:
            for s,handler in old.items(): signal.signal(s,handler)
            report={'run_id':run_id,'started':started,'finished':time.time(),'status':status,'counts':counts,
                    'release_commit':config.get('release_commit','UNVERIFIED'),
                    'checkpoint_sha256':file_hash(root/'checkpoint.sqlite') if (root/'checkpoint.sqlite').exists() else None,
                    'backlog_documents':state.db.execute("SELECT count(*) FROM documents WHERE status NOT IN ('complete','not_qualified')").fetchone()[0],
                    'candidate_statuses':{r[0]:r[1] for r in state.db.execute('SELECT status,count(*) FROM candidates GROUP BY status')},
                    'document_statuses':{r[0]:r[1] for r in state.db.execute('SELECT status,count(*) FROM documents GROUP BY status')},
                    'reserved_download_bytes_24h':state.db.execute('SELECT coalesce(sum(bytes),0) FROM downloads WHERE at>?',(time.time()-86400,)).fetchone()[0],
                    'local_free_bytes':shutil.disk_usage(root).free,
                    'requests_24h':state.db.execute('SELECT count(*) FROM requests WHERE at>?',(time.time()-86400,)).fetchone()[0]}
            with state.db:
                state.db.execute('UPDATE runs SET finished=?,status=?,payload=? WHERE id=?',
                                 (time.time(),status,json.dumps(report),run_id))
            report_ready[0]=True
            atomic_json(root/'report.json',report)
            try:
                checkpoint()
                report['checkpoint_sha256']=file_hash(root/'checkpoint.sqlite')
                atomic_json(root/'report.json',report)
                upload(root/'report.json',config['bucket'],'reports/'+run_day+'.json')
            finally:
                state.close()
            if status not in ('success','limited'):
                raise RuntimeError('worker ended: '+status)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--config',required=True); ap.add_argument('--data',required=True)
    ap.add_argument('--candidates',required=True); ap.add_argument('--allow-acquisition',action='store_true')
    ap.add_argument('--supervised-pilot-seconds',type=int)
    ap.add_argument('--continuous-cycle-seconds',type=int)
    args=ap.parse_args()
    run(json.loads(Path(args.config).read_text()),args.data,args.candidates,enabled=args.allow_acquisition,
        supervised_pilot_seconds=args.supervised_pilot_seconds,
        continuous_cycle_seconds=args.continuous_cycle_seconds)


if __name__=='__main__':
    main()
