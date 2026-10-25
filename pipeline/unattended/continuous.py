"""24/7 supervisor: bounded cycles, durable quota waits, and role-based AWS access.

Not enabled by import or installation. Claude integration is a separate consumer.
"""
import argparse
import json
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time
from .state import State, atomic_json, single_worker
from .worker import upload


def limits_for(config):
    values=config.get('limits',{})
    requested=(values.get('requests_per_minute',16),values.get('requests_per_hour',200),
               values.get('requests_per_rolling_day',900))
    verified=config.get('verified_api_limits')
    if not isinstance(verified,list) or len(verified)!=3 or any(type(x) is not int or x<1 for x in requested+tuple(verified)):
        raise ValueError('verified limits and positive request allocations required')
    return tuple(min(a,b,c) for a,b,c in zip(requested,verified,(16,200,900)))


def next_action(state,config,now):
    """Never clear quota reservations, and never infer a midnight allowance reset."""
    local_pause=now+state.request_delay(limits_for(config))
    quota_pause=max(local_pause,state.setting('blocked_until',0),state.setting('quota_recheck_at',0))
    retry_pause=state.setting('continuous_retry_at',0)
    if retry_pause>now:return 'WAITING_AFTER_ERROR',retry_pause
    docs=state.db.execute("SELECT status,sha FROM documents WHERE status NOT IN ('complete','not_qualified')").fetchall()
    # Already-downloaded text can be processed while authenticated API calls are paused.
    if any(row['sha'] for row in docs):return 'PROCESS_DOWNLOADED',now
    pending=state.db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving')").fetchone()[0]
    if not docs and not pending:return 'WAITING_FOR_CANDIDATES',now+300
    if quota_pause>now:return 'WAITING_FOR_QUOTA',quota_pause
    used=state.db.execute('SELECT coalesce(sum(bytes),0) FROM downloads WHERE at>?',(now-86400,)).fetchone()[0]
    if used+32*1024**2>2*1024**3:
        oldest=state.db.execute('SELECT min(at) FROM downloads WHERE at>?',(now-86400,)).fetchone()[0]
        return 'WAITING_FOR_DOWNLOAD_ALLOWANCE',oldest+86400+1
    return 'ACQUIRE',now


def supervise(config_path,root,candidates):
    config=json.loads(Path(config_path).read_text());root=Path(root)
    if config.get('continuous_enabled') is not True or config.get('acquisition_enabled') is not True:
        raise ValueError('continuous acquisition is disabled')
    if not config.get('notification_ready') or not config.get('source_retention'):
        raise ValueError('notification and retention readiness required')
    limits_for(config)
    if not (root/'state.sqlite').is_file():raise ValueError('existing initialized/restored state required')
    stop=[False]
    def halt(*_):stop[0]=True
    for sig in (signal.SIGTERM,signal.SIGINT):signal.signal(sig,halt)
    with single_worker(root/'continuous-supervisor.lock'):
        while not stop[0]:
            state=State(root/'state.sqlite')
            try:
                with Path(candidates).open() as queue:
                    state.seed(json.loads(line) for line in queue if line.strip())
                if config.get('bulk_pool_path'):
                    from .bulk_pool import replenish
                    replenish(state,config['bulk_pool_path'])
                action,wake=next_action(state,config,time.time())
                if shutil.disk_usage(root).free<2*1024**3:action,wake='WAITING_FOR_STORAGE',time.time()+300
            finally:state.close()
            if action in ('ACQUIRE','PROCESS_DOWNLOADED'):
                child=subprocess.Popen([sys.executable,'-m','pipeline.unattended.worker','--config',str(config_path),
                    '--data',str(root),'--candidates',str(candidates),'--allow-acquisition','--continuous-cycle-seconds','1200'])
                while child.poll() is None and not stop[0]:
                    try:child.wait(timeout=10)
                    except subprocess.TimeoutExpired:pass
                if stop[0] and child.poll() is None:
                    child.terminate()
                    try:child.wait(timeout=180)
                    except subprocess.TimeoutExpired:child.kill();child.wait()
                state=State(root/'state.sqlite')
                try:
                    # Network/credential failures back off durably instead of restart storms.
                    state.put_setting('continuous_retry_at',time.time()+(3600 if child.returncode else 30))
                finally:state.close()
                continue
            heartbeat={'mode':'continuous','status':action,'heartbeat':time.time(),'resume_not_before':wake,
                       'api_limits':limits_for(config),'note':'quota wait is normal, not lost progress'}
            atomic_json(root/'heartbeat.json',heartbeat)
            try:upload(root/'heartbeat.json',config['bucket'],'control/heartbeat.json')
            except Exception:print('Heartbeat upload failed; durable state retained',flush=True)
            print(json.dumps(heartbeat),flush=True)
            # Wake at least every four minutes for a fresh heartbeat or a newly supplied queue.
            until=min(wake,time.time()+240)
            while not stop[0] and time.time()<until:time.sleep(min(10,max(0,until-time.time())))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--data',required=True)
    ap.add_argument('--candidates',required=True);a=ap.parse_args();supervise(a.config,a.data,a.candidates)
