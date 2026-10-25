#!/usr/bin/env python3
"""Resume the existing authorized pilot from authenticated AWS CloudShell.

No login, provisioning, image build, token printing, or completed fixture rerun.
Requires AWS CLI and Python 3.11+. Results persist under ./work/claim-engine-activation.
Run again after an interruption to resume from existing pilot evidence.
"""
import argparse
import base64
import fcntl
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ACCOUNT = '020435124848'
REGION = 'us-east-2'
INSTANCE = 'i-01ddf80463d9c2964'
BUCKET = 'claim-engine-pilot-artifacts-ffr1qkexcoft'
TOPIC = 'arn:aws:sns:us-east-2:020435124848:claim-engine-pilot-alerts'
SECRET = 'arn:aws:secretsmanager:us-east-2:020435124848:secret:claim-engine/courtlistener-api-token-wTqzLf'
RELEASE = '153f03b8df91cddc3b040b6c059117b083fcc063'
WORKER_HASH = 'ddb145faf4c63e8178db229a12799f8fca15f799bd55c0dcf898559f22465abf'
FUNCTION = 'claim-engine-controller'
CUTOFF = 'claim-engine-supervised-pilot-cutoff'
LOGICAL_SCHEDULES = ('StopSchedule', 'WatchdogSchedule', 'MorningSchedule', 'StartSchedule')
ROOT = Path('work/claim-engine-activation')
JOURNAL = ROOT / 'progress.json'
STEP = 'initialization'


class CheckFailed(Exception):
    pass


class APIError(CheckFailed):
    pass


def aws(*args):
    p = subprocess.run(['aws', '--region', REGION, '--no-cli-pager', *args,
                        '--output', 'json'], capture_output=True, text=True, timeout=120)
    if p.returncode:
        # These calls never retrieve secret values. Keep the service's exact error.
        raise APIError(' '.join(args[:2]) + ': ' + p.stderr.strip())
    return json.loads(p.stdout or '{}')


def save(**fields):
    state.update(fields, updated_utc=datetime.now(timezone.utc).isoformat())
    tmp = JOURNAL.with_suffix('.tmp')
    tmp.write_text(json.dumps(state, indent=2) + '\n')
    os.replace(tmp, JOURNAL)


def check(condition, message):
    if not condition:
        raise CheckFailed(message)


def instance():
    return aws('ec2', 'describe-instances', '--instance-ids', INSTANCE)['Reservations'][0]['Instances'][0]


def wait_for(predicate, seconds, label):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        value = predicate()
        if value:
            return value
        time.sleep(10)
    raise CheckFailed(label + ' timed out after ' + str(seconds) + ' seconds')


def schedule_map():
    rows = aws('cloudformation', 'list-stack-resources', '--stack-name', 'claim-engine-pilot')
    result = {r['LogicalResourceId']: r['PhysicalResourceId']
              for r in rows['StackResourceSummaries'] if r['LogicalResourceId'] in LOGICAL_SCHEDULES}
    check(set(result) == set(LOGICAL_SCHEDULES), 'expected exactly four existing pilot schedules')
    return result


def set_schedule(name, enabled):
    old = aws('scheduler', 'get-schedule', '--name', name)
    keep = ('Name', 'GroupName', 'ScheduleExpression', 'StartDate', 'EndDate',
            'Description', 'ScheduleExpressionTimezone', 'FlexibleTimeWindow',
            'Target', 'KmsKeyArn', 'ActionAfterCompletion')
    request = {k: old[k] for k in keep if k in old}
    request['State'] = 'ENABLED' if enabled else 'DISABLED'
    aws('scheduler', 'update-schedule', '--cli-input-json', json.dumps(request))


def set_ready(ready):
    current = aws('lambda', 'get-function-configuration', '--function-name', FUNCTION)
    variables = current['Environment']['Variables'].copy()
    variables['READY'] = 'true' if ready else 'false'
    aws('lambda', 'update-function-configuration', '--function-name', FUNCTION,
        '--environment', json.dumps({'Variables': variables}))
    def finished():
        c = aws('lambda', 'get-function-configuration', '--function-name', FUNCTION)
        if c.get('LastUpdateStatus') == 'Failed':
            raise CheckFailed('Lambda update failed: ' + c.get('LastUpdateStatusReason', 'unspecified'))
        return c if c.get('LastUpdateStatus') == 'Successful' else None
    wait_for(finished, 180, 'controller environment update')


def remote(script, label, timeout=360):
    request = {'commands': [script], 'executionTimeout': [str(timeout)]}
    result = aws('ssm', 'send-command', '--instance-ids', INSTANCE,
                 '--document-name', 'AWS-RunShellScript', '--parameters', json.dumps(request),
                 '--timeout-seconds', '60')
    command = result['Command']['CommandId']
    save(last_ssm_command={'id': command, 'label': label})
    def finished():
        try:
            r = aws('ssm', 'get-command-invocation', '--command-id', command, '--instance-id', INSTANCE)
        except APIError as e:
            if 'InvocationDoesNotExist' in str(e):
                return None
            raise
        if r['Status'] in ('Pending', 'InProgress', 'Delayed'):
            return None
        (ROOT / (label + '.json')).write_text(json.dumps(r, indent=2) + '\n')
        check(r['Status'] == 'Success' and r.get('ResponseCode') == 0,
              label + ': ' + r['Status'] + '\n' + r.get('StandardOutputContent', '') +
              '\n' + r.get('StandardErrorContent', ''))
        print(label + ': passed', flush=True)
        return r
    return wait_for(finished, timeout + 90, label)


def start_for_administration():
    current = instance()['State']['Name']
    if current in ('stopping', 'pending'):
        wait_for(lambda: instance()['State']['Name'] in ('stopped', 'running'), 300, 'instance transition')
        current = instance()['State']['Name']
    if current == 'stopped':
        aws('ec2', 'start-instances', '--instance-ids', INSTANCE)
    else:
        check(current == 'running', 'worker is not available: ' + current)
    wait_for(lambda: instance()['State']['Name'] == 'running', 300, 'worker start')
    def online():
        rows = aws('ssm', 'describe-instance-information', '--filters',
                   json.dumps([{'Key': 'InstanceIds', 'Values': [INSTANCE]}]))['InstanceInformationList']
        return rows and rows[0]['PingStatus'] == 'Online'
    wait_for(online, 300, 'worker SSM registration')


def s3_json(key):
    with tempfile.TemporaryDirectory(dir=ROOT) as d:
        file = Path(d) / 'object.json'
        try:
            aws('s3api', 'get-object', '--bucket', BUCKET, '--key', key, str(file))
        except APIError as e:
            if any(c in str(e) for c in ('NoSuchKey', '(404)', 'Not Found')):
                return None
            raise
        return json.loads(file.read_text())


def reports():
    rows = aws('s3api', 'list-objects-v2', '--bucket', BUCKET, '--prefix', 'reports/pilot-')
    check(not rows.get('IsTruncated'), 'pilot report listing is truncated; refusing an ambiguous selection')
    keys = sorted((r['Key'] for r in rows.get('Contents', [])), reverse=True)
    return [s3_json(key) for key in keys[:10]]


def arm_cutoff(minutes=30):
    outputs = aws('cloudformation', 'describe-stacks', '--stack-name', 'claim-engine-pilot')['Stacks'][0]['Outputs']
    role = next(r['OutputValue'] for r in outputs if r['OutputKey'] == 'PilotStopRoleArn')
    when = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    req = {'Name': CUTOFF, 'ScheduleExpression': 'at(' + when.strftime('%Y-%m-%dT%H:%M:%S') + ')',
           'ScheduleExpressionTimezone': 'UTC', 'FlexibleTimeWindow': {'Mode': 'OFF'},
           'State': 'ENABLED', 'ActionAfterCompletion': 'DELETE',
           'Target': {'Arn': 'arn:aws:scheduler:::aws-sdk:ec2:stopInstances', 'RoleArn': role,
                      'Input': json.dumps({'InstanceIds': [INSTANCE]}),
                      'RetryPolicy': {'MaximumEventAgeInSeconds': 60, 'MaximumRetryAttempts': 0}}}
    try:
        aws('scheduler', 'get-schedule', '--name', CUTOFF)
    except APIError as e:
        if 'ResourceNotFoundException' not in str(e):
            raise
        operation = 'create-schedule'
    else:
        operation = 'update-schedule'
    aws('scheduler', operation, '--cli-input-json', json.dumps(req))
    save(cutoff_utc=when.isoformat(), cutoff_epoch=when.timestamp())


def remove_cutoff():
    try:
        aws('scheduler', 'delete-schedule', '--name', CUTOFF)
    except APIError as e:
        if 'ResourceNotFoundException' not in str(e):
            raise


def pilot_start_script():
    return '''#!/bin/bash
set -euo pipefail
mountpoint -q /var/lib/claim-engine
test "$(findmnt -rn -o UUID --target /var/lib/claim-engine)" = a903c6c6-4a68-4627-b594-ac5453f8d6a0
test ! -e /etc/claim-engine/APPROVED
if systemctl is-active --quiet claim-engine-pilot.service; then
  echo EXISTING_PILOT_RUNNING
  exit 0
fi
test "$(sha256sum /opt/claim-engine/pipeline/unattended/worker.py | cut -d' ' -f1)" = ''' + WORKER_HASH + '''
test -f /var/lib/claim-engine/state.sqlite
python3 - <<'UNIT'
import subprocess
show=lambda key:subprocess.check_output(['systemctl','show','claim-engine-pilot.service','--property',key,'--value'],text=True)
assert '--supervised-pilot-seconds 1200' in show('ExecStart'), 'pilot duration drift'
assert '/usr/sbin/shutdown -h now' in show('ExecStopPost'), 'automatic shutdown hook drift'
UNIT
# Current quota is dynamic; this is a live authorization check, not a fixture rerun.
python3 /etc/claim-engine/verify-quota.py
python3 - <<'CONFIG'
import json,pathlib
p=pathlib.Path('/etc/claim-engine/worker-config.json');c=json.loads(p.read_text())
assert c['courtlistener_secret_arn']==''' + repr(SECRET) + '''
assert c['release_commit']==''' + repr(RELEASE) + '''
assert c['source_retention']['approved'] is True
assert c['supervised_pilot_approved'] is True
assert len(c['verified_api_limits'])==3 and all(type(n) is int and n>0 for n in c['verified_api_limits'])
c['notification_ready']=True;c['acquisition_enabled']=True
p.write_text(json.dumps(c,indent=2)+'\\n')
CONFIG
install -o root -g claim-engine -m 0640 /dev/null /etc/claim-engine/PILOT_APPROVED
systemctl start --no-block claim-engine-pilot.service
'''


def verify_pilot(report):
    counts = report.get('counts', {})
    check(report.get('release_commit') == RELEASE, 'pilot release does not match the pinned deployed release')
    check(report.get('status') == 'success', 'pilot status: ' + str(report.get('status')))
    check(counts.get('downloaded', 0) > 0 and counts.get('fully_read', 0) > 0,
          'pilot has no confirmed newly downloaded and fully read documents: ' + json.dumps(counts))
    check(counts.get('partial', 0) == 0 and counts.get('failed', 0) == 0,
          'pilot contains failed or partial documents: ' + json.dumps(counts))
    check(report.get('backlog_documents') == 0, 'pilot left an unfinished document backlog')
    check(report.get('requests_24h', 10**9) <= 30, 'pilot exceeded its 30-request rolling-day cap')
    heartbeat = s3_json('control/heartbeat.json')
    check(heartbeat and heartbeat.get('run_id') == report['run_id'], 'heartbeat does not match the pilot report')
    check(heartbeat.get('status') == 'success' and heartbeat.get('counts') == counts,
          'final heartbeat status/counts do not agree with the pilot report')
    check(heartbeat.get('heartbeat', 0) >= report['finished'] - 300,
          'final pilot heartbeat predates completion by more than five minutes')
    current = instance()
    check(current['State']['Name'] == 'stopped', 'pilot has not automatically stopped the EC2 worker')
    previous_proof = (state.get('pilot_passed') and state.get('pilot_report', {}).get('run_id') == report['run_id']
                      and state.get('automatic_shutdown_verified'))
    reason = state['automatic_shutdown_reason'] if previous_proof else current.get('StateReason', {})
    check(reason.get('Code') == 'Client.InstanceInitiatedShutdown',
          'automatic shutdown not proven; EC2 StateReason=' + json.dumps(reason))
    manifest = s3_json('checkpoints/latest.json')
    check(manifest and manifest.get('schema_version') == 2, 'checkpoint manifest missing or wrong schema')
    with tempfile.TemporaryDirectory(dir=ROOT) as d:
        db = Path(d) / 'checkpoint.sqlite'
        metadata = aws('s3api', 'head-object', '--bucket', BUCKET, '--key', 'checkpoints/latest.sqlite')
        check(metadata['ContentLength'] < 256 * 1024**2, 'checkpoint exceeds validation size bound')
        aws('s3api', 'get-object', '--bucket', BUCKET, '--key', 'checkpoints/latest.sqlite', str(db))
        with db.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        check(digest == manifest['sha256'] == report['checkpoint_sha256'],
              'report and retained checkpoint SHA-256 do not match')
        import sqlite3
        with sqlite3.connect('file:' + str(db.resolve()) + '?mode=ro', uri=True) as conn:
            check(conn.execute('PRAGMA integrity_check').fetchone()[0] == 'ok', 'checkpoint SQLite integrity failed')
            acquired = conn.execute("SELECT count(*) FROM documents WHERE sha IS NOT NULL AND sha!=''").fetchone()[0]
            complete = conn.execute("SELECT count(*) FROM documents WHERE status='complete'").fetchone()[0]
    check(acquired >= counts['downloaded'] and complete >= counts['fully_read'],
          'checkpoint inventory cannot substantiate reported acquisition counts')
    save(pilot_passed=True, pilot_report=report, pilot_heartbeat=heartbeat,
         acquired_documents_total=acquired, complete_documents_total=complete,
         automatic_shutdown_verified=True, automatic_shutdown_reason=reason)
    print(json.dumps({'pilot_counts': counts, 'acquired_documents_total': acquired,
                      'complete_documents_total': complete, 'heartbeat': heartbeat,
                      'automatic_shutdown': reason}, indent=2), flush=True)


def nightly_setup_script():
    return '''#!/bin/bash
set -euo pipefail
# Leave enough time for SSM to return; no service is started during this preparation.
trap 'shutdown -h +1' EXIT
mountpoint -q /var/lib/claim-engine
python3 - <<'CONFIG'
import csv,json,pathlib,sqlite3
p=pathlib.Path('/etc/claim-engine/worker-config.json');c=json.loads(p.read_text())
assert c['release_commit']==''' + repr(RELEASE) + '''
assert c['courtlistener_secret_arn']==''' + repr(SECRET) + '''
c['source_retention']={'approved':True,'scope':'authorized private live pilot, including approved overnight runs','access':'private','automatic_deletion':False}
c['supervised_pilot_approved']=False;c['acquisition_enabled']=True;c['notification_ready']=True
p.write_text(json.dumps(c,indent=2)+'\\n')
# Stage at most twenty public metadata leads from the already deployed registry.
# These are unverified leads, not acquired or verified cases. No API call is made here.
db=sqlite3.connect('file:/var/lib/claim-engine/state.sqlite?mode=ro',uri=True)
done={r[0] for r in db.execute("SELECT id FROM candidates WHERE status IN ('accepted','rejected')")};db.close()
rows=[];seen=set()
with open('/opt/claim-engine/knowledge-base/acquisition/litigation-exhibits/candidate_dockets_leads.csv') as f:
 for row in csv.DictReader(f):
  key=row.get('cl_docket_id','').strip()
  if key.isdigit() and key not in seen and key not in done:
   seen.add(key);rows.append({'docket_id':key,'recap_resolvable':True,'qualification':'UNVERIFIED_PROPERTY_INSURANCE_METADATA_LEAD','source':'existing candidate_dockets_leads.csv'})
  if len(rows)==20:break
pathlib.Path('/etc/claim-engine/candidates.jsonl').write_text(''.join(json.dumps(r)+'\\n' for r in rows))
print(json.dumps({'staged_unverified_metadata_leads':len(rows)}))
CONFIG
chown root:claim-engine /etc/claim-engine/worker-config.json /etc/claim-engine/candidates.jsonl
chmod 0640 /etc/claim-engine/worker-config.json /etc/claim-engine/candidates.jsonl
rm -f /etc/claim-engine/PILOT_APPROVED
systemctl disable claim-engine-pilot.service
install -o root -g claim-engine -m 0640 /dev/null /etc/claim-engine/APPROVED
systemctl enable claim-engine-worker.service
test "$(systemctl is-enabled claim-engine-worker.service)" = enabled
'''


def snapshot():
    current = instance()
    config = aws('lambda', 'get-function-configuration', '--function-name', FUNCTION)
    concurrency = aws('lambda', 'get-function-concurrency', '--function-name', FUNCTION)
    schedules = {k: aws('scheduler', 'get-schedule', '--name', v)['State'] for k, v in schedule_map().items()}
    subscriptions = aws('sns', 'list-subscriptions-by-topic', '--topic-arn', TOPIC)['Subscriptions']
    result = {'worker_state': current['State']['Name'], 'worker_state_reason': current.get('StateReason'),
              'schedule_states': schedules, 'controller_ready': config['Environment']['Variables'].get('READY'),
              'controller_reserved_concurrency': concurrency.get('ReservedConcurrentExecutions'),
              'sns_confirmed': any(s.get('Endpoint', '').lower() == 'ceo@claimwarriors.com' and
                                   s['SubscriptionArn'].startswith('arn:') for s in subscriptions),
              'latest_heartbeat': s3_json('control/heartbeat.json')}
    save(actual_status=result)
    return result


def fail_closed():
    errors = []
    try:
        managed = schedule_map()
    except Exception as e:
        errors.append('schedule inventory: ' + str(e))
        managed = state.get('managed_schedules', {})
    for logical, name in managed.items():
        try:
            set_schedule(name, False)
        except Exception as e:
            errors.append(logical + ': ' + str(e))
    try:
        set_ready(False)
    except Exception as e:
        errors.append('READY=false: ' + str(e))
    try:
        aws('lambda', 'put-function-concurrency', '--function-name', FUNCTION,
            '--reserved-concurrent-executions', '0')
    except Exception as e:
        errors.append('controller throttle: ' + str(e))
    try:
        if instance()['State']['Name'] in ('running', 'pending'):
            aws('ec2', 'stop-instances', '--instance-ids', INSTANCE)
    except Exception as e:
        errors.append('worker stop: ' + str(e))
    save(failure_cleanup_errors=errors)


def activate():
    global STEP
    STEP = 'STS account verification'
    identity = aws('sts', 'get-caller-identity')
    check(identity['Account'] == ACCOUNT, 'wrong AWS account: ' + identity['Account'])
    save(account_verified=ACCOUNT)
    STEP = 'SNS subscription confirmation'
    subs = aws('sns', 'list-subscriptions-by-topic', '--topic-arn', TOPIC)['Subscriptions']
    check(any(s.get('Endpoint', '').lower() == 'ceo@claimwarriors.com' and
              s['SubscriptionArn'].startswith('arn:') for s in subs),
          'SNS subscription for ceo@claimwarriors.com is not confirmed')
    save(sns_confirmed=True)
    if state.get('completed'):
        STEP = 'verification of previously completed activation'
        actual = snapshot()
        check(all(v == 'ENABLED' for v in actual['schedule_states'].values())
              and actual['controller_ready'] == 'true'
              and actual['controller_reserved_concurrency'] == 1,
              'completed activation journal does not match current controls; live state is recorded')
        print(json.dumps(actual, indent=2))
        return
    STEP = 'existing deployment admission controls'
    schedules = schedule_map()
    save(managed_schedules=schedules)
    for name in schedules.values():
        set_schedule(name, False)
    set_ready(False)
    save(admission_closed=True)
    STEP = 'existing pilot evidence'
    existing = reports()
    report = existing[0] if existing else None
    if not report:
        heartbeat = s3_json('control/heartbeat.json') or {}
        if not state.get('pilot_requested'):
            check(not str(heartbeat.get('run_id', '')).startswith('pilot-'),
                  'pilot heartbeat exists without a report or local journal; inspect it before starting another run')
            save(pilot_requested=True, pilot_requested_epoch=time.time())
            STEP = 'independent pilot cutoff'
            arm_cutoff(15)
            STEP = 'worker start and SSM registration'
            start_for_administration()
            aws('sns', 'publish', '--topic-arn', TOPIC, '--subject', 'Claim Engine supervised pilot starting',
                '--message', 'Authorized bounded pilot starting on the existing worker. No token or source content is included. Overnight schedules remain disabled.')
            arm_cutoff(30)
            STEP = 'supervised pilot start'
            remote(pilot_start_script(), 'pilot-start')
            save(pilot_start_command_completed=True)
        else:
            # Never restart an ambiguous or interrupted pilot automatically.
            check(instance()['State']['Name'] in ('running', 'stopping'),
                  'prior pilot request has no report and worker is stopped; no automatic restart was attempted')
        STEP = 'pilot report, live heartbeat, and automatic stop'
        deadline = min(state.get('cutoff_epoch', time.time() + 1800), time.time() + 1800)
        while time.time() < deadline:
            heartbeat = s3_json('control/heartbeat.json') or {}
            run = heartbeat.get('run_id', '')
            if str(run).startswith('pilot-'):
                check(heartbeat.get('heartbeat', 0) > time.time() - 600,
                      'pilot heartbeat is stale by more than ten minutes')
                print(json.dumps({'heartbeat_status': heartbeat.get('status'), 'counts': heartbeat.get('counts'),
                                  'heartbeat_utc': datetime.fromtimestamp(heartbeat['heartbeat'], timezone.utc).isoformat()}), flush=True)
                report = s3_json('reports/' + run + '.json')
                if report and instance()['State']['Name'] == 'stopped':
                    break
            time.sleep(20)
        check(report is not None, 'no durable pilot report before the external cutoff')
    STEP = 'actual pilot acquisition, checkpoint, and automatic-shutdown proof'
    verify_pilot(report)
    remove_cutoff()
    STEP = 'required controller reserved concurrency = 1'
    # This is reserved concurrency, not billable provisioned concurrency. If the
    # account quota rejects it, report AWS's exact error and leave schedules off.
    aws('lambda', 'put-function-concurrency', '--function-name', FUNCTION,
        '--reserved-concurrent-executions', '1')
    check(aws('lambda', 'get-function-concurrency', '--function-name', FUNCTION)
          .get('ReservedConcurrentExecutions') == 1, 'controller concurrency verification failed')
    STEP = 'controller refuses starts before admission is enabled'
    response = ROOT / 'controller-admission-test.json'
    invocation = aws('lambda', 'invoke', '--function-name', FUNCTION,
                     '--cli-binary-format', 'base64', '--payload', base64.b64encode(b'{"action":"start"}').decode(), str(response))
    check(not invocation.get('FunctionError'), 'controller invocation failed before admission')
    check(json.loads(response.read_text()).get('status') == 'not_admitted', 'controller unexpectedly admitted a start')
    STEP = 'nightly service configuration on existing host'
    if not state.get('nightly_service_configured'):
        check(not state.get('nightly_configuration_requested'),
              'prior nightly configuration was interrupted; inspect its saved SSM command before restarting this worker')
        arm_cutoff(15)
        start_for_administration()
        save(nightly_configuration_requested=True)
        remote(nightly_setup_script(), 'nightly-service-configuration')
        save(nightly_service_configured=True)
    wait_for(lambda: instance()['State']['Name'] == 'stopped', 240, 'configuration shutdown')
    remove_cutoff()
    STEP = 'nightly schedule activation'
    set_ready(True)
    # Enable all stop/report controls first. Start is always last.
    for logical in LOGICAL_SCHEDULES:
        set_schedule(schedules[logical], True)
    result = snapshot()
    check(all(v == 'ENABLED' for v in result['schedule_states'].values()), 'not all four schedules are enabled')
    check(result['controller_ready'] == 'true' and result['controller_reserved_concurrency'] == 1,
          'controller readiness changed during activation')
    save(completed=True, failed_check=None)
    aws('sns', 'publish', '--topic-arn', TOPIC, '--subject', 'Claim Engine pilot passed; overnight schedules enabled',
        '--message', json.dumps({'pilot_counts': state['pilot_report']['counts'],
                                 'automatic_shutdown_verified': True, 'schedule_states': result['schedule_states']}))
    print(json.dumps(state, indent=2), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--status-only', action='store_true')
    args = parser.parse_args()
    os.umask(0o077)
    ROOT.mkdir(parents=True, exist_ok=True)
    if not args.status_only:
        activation_lock = (ROOT / 'activation.lock').open('a')
        try:
            fcntl.flock(activation_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit('Another activation process is already running; use --status-only.')
    state = json.loads(JOURNAL.read_text()) if JOURNAL.exists() else {}
    try:
        if args.status_only:
            STEP = 'read-only status check'
            identity = aws('sts', 'get-caller-identity')
            check(identity['Account'] == ACCOUNT, 'wrong AWS account')
            print(json.dumps(snapshot(), indent=2))
        else:
            activate()
    except Exception as e:
        if args.status_only:
            save(status_check_error=str(e))
        else:
            save(completed=False, failed_check=STEP, error=str(e))
        # Do not mutate any resources when the account/SNS checks fail.
        if state.get('admission_closed') and not args.status_only and STEP not in (
                'STS account verification', 'SNS subscription confirmation'):
            try:
                fail_closed()
            except Exception as cleanup:
                save(cleanup_error=str(cleanup))
        try:
            if state.get('account_verified') == ACCOUNT:
                snapshot()
        except Exception:
            pass
        if state.get('sns_confirmed') and not args.status_only:
            try:
                aws('sns', 'publish', '--topic-arn', TOPIC, '--subject', 'Claim Engine activation blocked',
                    '--message', json.dumps({'failed_check': STEP, 'error': str(e)[:1500],
                                           'pilot_counts': state.get('pilot_report', {}).get('counts')}))
            except Exception:
                pass
        print(json.dumps(state, indent=2), flush=True)
        print('FAILED CHECK: ' + STEP + ': ' + str(e), file=sys.stderr)
        sys.exit(1)
