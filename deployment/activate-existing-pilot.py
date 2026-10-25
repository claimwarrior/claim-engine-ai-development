#!/usr/bin/env python3
"""Run the already-deployed, owner-authorized pilot from AWS CloudShell.

No browser login, secret value retrieval, instance creation, volume formatting,
stack replacement, or overnight schedule enablement. Uses CloudShell's identity.
Default invocation is read-only. --run-pilot runs one bounded live docket.
"""
import argparse
import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys
import time
import uuid

ACCOUNT = INSTANCE = VOLUME = VOLUME_UUID = BUCKET = TOPIC = EMAIL = SECRET = None
REGION = 'us-east-2'
RELEASE = '153f03b8df91cddc3b040b6c059117b083fcc063+qualification-'+'ee63f54b2b96'
EXPECTED_BLOBS = {'pipeline/classify12.py': '35a53c66c05e0c62972bc39eb32f8561f2161a10', 'pipeline/classify13.py': '789697896513fe93cf3309fc0ed8cdee8664aee6', 'pipeline/document_quality.py': '2cb6c78d4de0ebe01160b54e3faa0910a13201a5', 'pipeline/hv_filter.py': 'ee63f54b2b9654ff075544f3b1195ff69ea46c23', 'pipeline/unattended/__init__.py': 'f93f010271e8962614ea0e69197633a6131607ed', 'pipeline/unattended/http.py': 'acfd015c05e5597ae439f04fa76c360e87d0454e', 'pipeline/unattended/reading.py': 'a7682a248636eafeaa92418fec2f979c19eb361f', 'pipeline/unattended/state.py': 'b63e26f24467beba1d451e94c038e0e0e2d67561', 'pipeline/unattended/worker.py': '9db798bc5c2796622cf84de241251627d9e1b6ba', 'pipeline/v13_issues_rels.py': 'a2fbdf71af0f64769234b92791e4d7abf1045887'}


QUALIFICATION_OLD_BLOB = 'f1aa30e36f75bb1fa7774939499ee5330c39cf3e'
QUALIFICATION_PATCH = 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiUGhhc2UgMyAtIGNvbmZpZ3VyYWJsZSBoaWdoLXZhbHVlIGNhbmRpZGF0ZSBmaWx0ZXIuIFNjb3JlcyBhIGRvY2tldCdzIEFWQUlMQUJMRSBkb2N1bWVudHMgYWdhaW5zdApldmlkZW5jZSBzaWduYWxzIGFuZCBhc3NpZ25zIGEgUkFOS0lORyB0aWVyLiBJTVBPUlRBTlQ6IHRpdGxlcy9kZXNjcmlwdGlvbnMgYXJlIHVzZWQgZm9yIFJBTktJTkcgT05MWTsKdGhlIEZJTkFMIGV2aWRlbmNlIGNsYXNzaWZpY2F0aW9uIG11c3QgY29tZSBmcm9tIHJlYWRpbmcgdGhlIGFjdHVhbCBkb2N1bWVudHMgKHJlYWQtZmlyc3Qgc3RhZ2UpLiBUaGlzCmNvbXBvbmVudCBkZWNpZGVzIHdoYXQgdG8gc3BlbmQgYSByZXNvbHZlL2Rvd25sb2FkIG9uLCBub3Qgd2hhdCBhIGNhc2UgJ2NvbnRhaW5zJy4KCkNvbmZpZyBpcyBhIGRpY3Qgb2Yge3NpZ25hbDogKHJlZ2V4LCB3ZWlnaHQpfTsgb3ZlcnJpZGUgdG8gcmV0dW5lIHdpdGhvdXQgY2hhbmdpbmcgY29kZS4KIiIiCmltcG9ydCByZQpERUZBVUxUX1NJR05BTFMgPSB7CiAjIHNpZ25hbCBuYW1lOiAgICAgICAgICAgICAgICAgKHJlZ2V4IG9uIGRvYyBkZXNjcmlwdGlvbiwgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICB3ZWlnaHQpCiAnY2Fycmllcl9lbmdpbmVlcmluZ19yZXBvcnQnOiAgKHInKGNhcnJpZXJ8ZGVmZW5kYW50fGluc3VyZXIpW14uXXswLDMwfShlbmdpbmVlcnxmb3JlbnNpYyl8ZW5naW5lZXJ8Zm9yZW5zaWN8aGFhZycsIDEwKSwKICdpbmRlcGVuZGVudF9lbmdpbmVlcmluZ19yZXBvcnQnOihyJyhwbGFpbnRpZmZ8aW5zdXJlZHxpbmRlcGVuZGVudClbXi5dezAsMzB9KGVuZ2luZWVyfGZvcmVuc2ljKScsICAgICAgICAgICAgICAgICAxMCksCiAjIEEgdGVjaG5pY2FsIGluc3BlY3Rpb24gdGl0bGUgaXMgYSByZWFzb24gdG8gUkVBRCwgbm90IHByb29mIG9mIGF1dGhvcnNoaXAgb3IgZmluZGluZ3MuCiAndGVjaG5pY2FsX2luc3BlY3Rpb25fcmVwb3J0JzogKHInXGIoPzpyb29mfHN0cnVjdHVyYWx8cGx1bWJpbmd8YnVpbGRpbmd8cHJvcGVydHl8Y2F1c2UgYW5kIG9yaWdpbilcYltefF17MCwxMjB9XGIoPzppbnNwZWN0aW9ufGNvbnN1bHRpbmcpXGJbXnxdezAsNTB9XGJyZXBvcnRcYnxcYig/OnJvb2Z8c3RydWN0dXJhbHxwbHVtYmluZ3xidWlsZGluZ3xwcm9wZXJ0eSkgaW5zcGVjdGlvbiByZXBvcnRcYicsIDgpLAogJ2NvbXBldGluZ19leHBlcnRfb3BpbmlvbnMnOiAgIChyJ3JlYnV0dGFsfGNvbXBldGluZ3xvcHBvc2luZyBleHBlcnR8c3VwcGxlbWVudGFsIGV4cGVydCcsICAgICAgICAgICAgICAgICAgICAgICAgOSksCiAnZGVuaWFsX29yX2NvdmVyYWdlX2xldHRlcic6ICAgKHInZGVuaWFsfGRlY2xpbnxjb3ZlcmFnZSAoZGV0ZXJtaW5hdGlvbnxkZWNpc2lvbnxwb3NpdGlvbil8cmVzZXJ2YXRpb24gb2YgcmlnaHRzJyw4KSwKICdjYXJyaWVyX29yX2luZGVwZW5kZW50X2VzdGltYXRlJzoocidlc3RpbWF0ZXx4YWN0aW1hdGV8c2NvcGUgb2YgKHJlcGFpcnx3b3JrKXxhcHByYWlzYWwgYXdhcmR8c3VwcGxlbWVudCcsICAgICAgIDgpLAogJ2luc3BlY3Rpb25fcGhvdG9ncmFwaHMnOiAgICAgIChyJ3Bob3RvfHBob3RvZ3JhcGh8XGJmaWd1cmVzP1xiJywgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIDQpLAogJ3Rlc3Rpbmdfb3JfbWVhc3VyZW1lbnRzJzogICAgIChyJ3Rlc3QoaW5nfGVkKXxsYWJvcmF0fG1vaXN0dXJlfHNhbXBsZXxtZWFzdXJlbWVudCcsICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgNiksCiAnY292ZXJhZ2VfZGlzcHV0ZSc6ICAgICAgICAgICAgKHInY292ZXJhZ2V8ZXhjbHVzaW9ufGNvdmVyZWQgY2F1c2V8Zmlyc3QuP3BhcnR5JywgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICA1KSwKICdidXNpbmVzc19pbnRlcnJ1cHRpb24nOiAgICAgICAocididXNpbmVzcyBpbnRlcnJ1cHRpb258cGVyaW9kIG9mIHJlc3RvcmF0aW9ufGxvc3QgKGluY29tZXxwcm9maXRzKXxleHRyYSBleHBlbnNlJyw3KSwKICdjb3VydF90ZWNobmljYWxfZmluZGluZyc6ICAgICAocidmaW5kaW5ncyBvZiBmYWN0fGNvbmNsdXNpb25zIG9mIGxhd3xtZW1vcmFuZHVtIChvcGluaW9ufGFuZCBvcmRlcil8c3VtbWFyeSBqdWRnbWVudCcsNyksCn0KVElFUl9SVUxFUyA9IHsKICMgdGllcjogcHJlZGljYXRlIG92ZXIgdGhlIHNldCBvZiBtYXRjaGVkIHNpZ25hbCBuYW1lcwogJ0EnOiBsYW1iZGEgczogKCdjYXJyaWVyX2VuZ2luZWVyaW5nX3JlcG9ydCcgaW4gcyBvciAnaW5kZXBlbmRlbnRfZW5naW5lZXJpbmdfcmVwb3J0JyBpbiBzKQogICAgICAgICAgICAgICAgYW5kIChzICYgeydkZW5pYWxfb3JfY292ZXJhZ2VfbGV0dGVyJywnY2Fycmllcl9vcl9pbmRlcGVuZGVudF9lc3RpbWF0ZScsJ2NvdXJ0X3RlY2huaWNhbF9maW5kaW5nJywnY29tcGV0aW5nX2V4cGVydF9vcGluaW9ucyd9KSwKICdCJzogbGFtYmRhIHM6IGJvb2wocyAmIHsnY2Fycmllcl9lbmdpbmVlcmluZ19yZXBvcnQnLCdpbmRlcGVuZGVudF9lbmdpbmVlcmluZ19yZXBvcnQnLCd0ZWNobmljYWxfaW5zcGVjdGlvbl9yZXBvcnQnLCdkZW5pYWxfb3JfY292ZXJhZ2VfbGV0dGVyJywnY2Fycmllcl9vcl9pbmRlcGVuZGVudF9lc3RpbWF0ZScsJ3Rlc3Rpbmdfb3JfbWVhc3VyZW1lbnRzJywnYnVzaW5lc3NfaW50ZXJydXB0aW9uJ30pLAogJ0MnOiBsYW1iZGEgczogYm9vbChzICYgeydjb3VydF90ZWNobmljYWxfZmluZGluZycsJ2luc3BlY3Rpb25fcGhvdG9ncmFwaHMnLCdjb3ZlcmFnZV9kaXNwdXRlJ30pLAp9CmNsYXNzIEhpZ2hWYWx1ZUZpbHRlcjoKICAgIGRlZiBfX2luaXRfXyhzZWxmLCBzaWduYWxzPU5vbmUsIHRpZXJfcnVsZXM9Tm9uZSk6CiAgICAgICAgc2VsZi5zaWduYWxzPXtrOihyZS5jb21waWxlKHZbMF0scmUuSSksdlsxXSkgZm9yIGssdiBpbiAoc2lnbmFscyBvciBERUZBVUxUX1NJR05BTFMpLml0ZW1zKCl9CiAgICAgICAgc2VsZi50aWVyX3J1bGVzPXRpZXJfcnVsZXMgb3IgVElFUl9SVUxFUwogICAgZGVmIHNjb3JlX2RvY2tldChzZWxmLCBkb2NfZGVzY3JpcHRpb25zKToKICAgICAgICAiIiJkb2NfZGVzY3JpcHRpb25zOiBsaXN0IG9mIHN0cmluZ3MgKGRvY2tldC1lbnRyeS9kb2N1bWVudCBkZXNjcmlwdGlvbnMpLiBSZXR1cm5zICh0aWVyLCBzY29yZSwgbWF0Y2hlZF9zaWduYWxzKS4iIiIKICAgICAgICBtYXRjaGVkPXNldCgpOyBzY29yZT0wCiAgICAgICAgam9pbmVkPScgfHwgJy5qb2luKGRvY19kZXNjcmlwdGlvbnMgb3IgW10pCiAgICAgICAgZm9yIG5hbWUsKHJ4LHcpIGluIHNlbGYuc2lnbmFscy5pdGVtcygpOgogICAgICAgICAgICBpZiByeC5zZWFyY2goam9pbmVkKTogbWF0Y2hlZC5hZGQobmFtZSk7IHNjb3JlKz13CiAgICAgICAgIyBjb21wZXRpbmcgZW5naW5lZXJpbmcgaWYgQk9USCBjYXJyaWVyIGFuZCBpbmRlcGVuZGVudCBlbmdpbmVlciBhcHBlYXIsIG9yID49MiBlbmdpbmVlci10eXBlIGRvY3MKICAgICAgICBlbmdfZG9jcz1zdW0oMSBmb3IgZCBpbiAoZG9jX2Rlc2NyaXB0aW9ucyBvciBbXSkgaWYgcmUuc2VhcmNoKHInZW5naW5lZXJ8Zm9yZW5zaWMnLGQscmUuSSkpCiAgICAgICAgaWYgZW5nX2RvY3M+PTI6IG1hdGNoZWQuYWRkKCdjb21wZXRpbmdfZXhwZXJ0X29waW5pb25zJyk7IHNjb3JlKz05CiAgICAgICAgZm9yIHRpZXIgaW4gKCdBJywnQicsJ0MnKToKICAgICAgICAgICAgaWYgc2VsZi50aWVyX3J1bGVzW3RpZXJdKG1hdGNoZWQpOiByZXR1cm4gdGllciwgc2NvcmUsIHNvcnRlZChtYXRjaGVkKQogICAgICAgIHJldHVybiAnUkVKRUNUJywgc2NvcmUsIHNvcnRlZChtYXRjaGVkKQppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKICAgIGY9SGlnaFZhbHVlRmlsdGVyKCkKICAgIHRlc3RzPVtbJ0NhcnJpZXIgZW5naW5lZXJpbmcgcmVwb3J0IG9mIHJvb2YnLCdJbmRlcGVuZGVudCBlbmdpbmVlcmluZyByZXBvcnQnLCdYYWN0aW1hdGUgZXN0aW1hdGUnXSwKICAgICAgICAgICBbJ0NvbXBsYWludCcsJ1N1bW1vbnMnLCdDaXZpbCBjb3ZlciBzaGVldCddLAogICAgICAgICAgIFsnTWVtb3JhbmR1bSBPcGluaW9uIGFuZCBPcmRlcicsJ1BsYWludGlmZiBleHBlcnQgZGVjbGFyYXRpb24nXV0KICAgIGZvciB0IGluIHRlc3RzOiBwcmludChmLnNjb3JlX2RvY2tldCh0KSwnPD0nLHQpCg=='
STACK = 'claim-engine-pilot'


def load_targets(clients, account, email, volume_uuid, stack):
    """Resolve private resource identities inside CloudShell; never store them in Git."""
    global ACCOUNT, INSTANCE, VOLUME, VOLUME_UUID, BUCKET, TOPIC, EMAIL, SECRET, STACK
    actual=clients['sts'].get_caller_identity()['Account']
    if actual != account: raise RuntimeError('Wrong AWS account')
    ACCOUNT, EMAIL, VOLUME_UUID, STACK = account, email, volume_uuid, stack
    resources=clients['cloudformation'].describe_stack_resources(StackName=stack)['StackResources']
    by_name={r['LogicalResourceId']:r['PhysicalResourceId'] for r in resources}
    INSTANCE, BUCKET = by_name['Worker'], by_name['Artifacts']
    detail=clients['cloudformation'].describe_stacks(StackName=stack)['Stacks'][0]
    parameters={p['ParameterKey']:p['ParameterValue'] for p in detail.get('Parameters',[])}
    SECRET=parameters['CourtListenerArn']
    ec2=clients['ec2'].describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]
    VOLUME=next(m['Ebs']['VolumeId'] for m in ec2['BlockDeviceMappings'] if m['DeviceName']=='/dev/sdf')
    TOPIC=f'arn:aws:sns:{REGION}:{ACCOUNT}:claim-engine-pilot-alerts'


def preflight(clients):
    identity = clients['sts'].get_caller_identity()
    if identity['Account'] != ACCOUNT:
        raise RuntimeError('Wrong AWS account; no changes made')
    stack = clients['cloudformation'].describe_stack_resources(StackName=STACK)['StackResources']
    workers = [r['PhysicalResourceId'] for r in stack if r['LogicalResourceId'] == 'Worker']
    if workers != [INSTANCE]:
        raise RuntimeError('Stack worker does not match the recorded deployment')
    reservations = clients['ec2'].describe_instances(InstanceIds=[INSTANCE])['Reservations']
    instance = reservations[0]['Instances'][0]
    if instance['InstanceType'] != 't3.small' or instance['State']['Name'] != 'stopped':
        raise RuntimeError('Expected stopped t3.small; existing running work will not be interrupted')
    if instance.get('MetadataOptions', {}).get('HttpTokens') != 'required':
        raise RuntimeError('IMDSv2 requirement missing')
    volumes = clients['ec2'].describe_volumes(VolumeIds=[VOLUME])['Volumes']
    if not volumes[0]['Encrypted'] or not any(a['InstanceId'] == INSTANCE and a['State'] == 'attached' for a in volumes[0]['Attachments']):
        raise RuntimeError('Recorded encrypted data volume is not attached')
    subscriptions = []
    for page in clients['sns'].get_paginator('list_subscriptions_by_topic').paginate(TopicArn=TOPIC):
        subscriptions.extend(page['Subscriptions'])
    if not any(s.get('Protocol') == 'email' and s.get('Endpoint', '').lower() == EMAIL
               and s.get('SubscriptionArn', '').startswith('arn:') for s in subscriptions):
        raise RuntimeError('SNS email is not confirmed; no compute started')
    metadata = clients['secretsmanager'].describe_secret(SecretId=SECRET)
    if metadata.get('ARN') != SECRET or metadata.get('DeletedDate'):
        raise RuntimeError('Expected existing secret unavailable')
    clients['s3'].head_bucket(Bucket=BUCKET)
    # Only inspect schedules owned by this stack, never unrelated account schedules.
    schedules = []
    for resource in stack:
        if resource['ResourceType'] == 'AWS::Scheduler::Schedule':
            physical = resource['PhysicalResourceId']
            if '/' in physical:
                group, name = physical.rsplit('/', 1)
                group = group.rsplit('/', 1)[-1]
            else:
                group, name = 'default', physical
            item = clients['scheduler'].get_schedule(GroupName=group, Name=name)
            schedules.append({'name': name, 'state': item['State']})
            if item['State'] != 'DISABLED':
                raise RuntimeError('Overnight schedule already active; stop to avoid overlapping operation')
    return {'account': ACCOUNT, 'region': REGION, 'worker': INSTANCE,
            'worker_state': 'stopped', 'sns_confirmed': True, 'secret_metadata_verified': True,
            'overnight_schedules': schedules}


def host_program():
    """No token value is in SSM parameters, command history, or this script."""
    return r'''
import base64,hashlib,json,os,pathlib,pwd,sqlite3,subprocess,sys
root=pathlib.Path('/var/lib/claim-engine')
source=pathlib.Path('/opt/claim-engine')
mount=subprocess.check_output(['findmnt','-n','-o','UUID','--target',str(root)],text=True).strip()
if mount != VOLUME_UUID: raise RuntimeError('Incorrect data-volume mount')
for name,expected in EXPECTED_BLOBS.items():
    data=(source/name).read_bytes()
    actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if actual != expected and not (name=='pipeline/hv_filter.py' and actual==QUALIFICATION_OLD_BLOB):
        raise RuntimeError('Pinned code mismatch: '+name)
# Reviewed patch only; refuse to overwrite any unrelated deployed code.
patched=base64.b64decode(QUALIFICATION_PATCH)
expected=EXPECTED_BLOBS['pipeline/hv_filter.py']
if hashlib.sha1(b'blob '+str(len(patched)).encode()+b'\0'+patched).hexdigest()!=expected:
    raise RuntimeError('Qualification patch checksum mismatch')
target=source/'pipeline/hv_filter.py'
if target.read_bytes()!=patched:
    backup=target.with_suffix('.py.before-qualification')
    if not backup.exists():backup.write_bytes(target.read_bytes())
    tmp=target.with_suffix('.py.new')
    with tmp.open('wb') as f:
        f.write(patched);f.flush();os.fsync(f.fileno())
    os.chmod(tmp,0o644);os.replace(tmp,target)
if not (root/'state.sqlite').is_file(): raise RuntimeError('Existing durable state missing; do not initialize/reset')
with sqlite3.connect('file:'+str(root/'state.sqlite')+'?mode=ro',uri=True) as db:
    if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok': raise RuntimeError('State integrity check failed')
    if db.execute("SELECT count(*) FROM runs WHERE status='running'").fetchone()[0]:
        raise RuntimeError('Prior run still marked running; operator recovery required')
    if db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving') AND id!='61586764'").fetchone()[0]:
        raise RuntimeError('Other candidate backlog exists; do not expand the single-docket pilot implicitly')
    if db.execute("SELECT count(*) FROM documents WHERE status NOT IN ('complete','not_qualified') AND docket!='61586764'").fetchone()[0]:
        raise RuntimeError('Other document backlog exists; operator review required')
for unit in ['claim-engine-worker.service','claim-engine-pilot.service','claim-engine-cloudshell-pilot.service']:
    if subprocess.run(['systemctl','is-active','--quiet',unit]).returncode == 0:
        raise RuntimeError('Worker already active')
if (pathlib.Path('/etc/claim-engine')/'APPROVED').exists():
    raise RuntimeError('Nightly approval already installed; do not overwrite existing activation')
# Reopen only the false-negative pilot lead. Preserve quotas and all other state.
sys.path.insert(0,str(source))
from pipeline.hv_filter import HighValueFilter
with sqlite3.connect(root/'state.sqlite') as db:
    candidate=db.execute("SELECT status,payload FROM candidates WHERE id='61586764'").fetchone()
    if candidate and candidate[0]=='rejected':
        descriptions=[json.loads(row[0]).get('description','') for row in db.execute(
            "SELECT payload FROM documents WHERE docket='61586764'")]
        tier,score,signals=HighValueFilter().score_docket(descriptions)
        if tier not in ('A','B'):raise RuntimeError('Recorded pilot docket still does not qualify; no requeue')
        payload=json.loads(candidate[1]);payload.pop('_next_url',None);payload.pop('_seen_pages',None)
        payload['reopened_by']='reviewed-technical-inspection-ranking-fix'
        db.execute("UPDATE candidates SET status='pending',error=NULL,payload=? WHERE id='61586764'",(json.dumps(payload),))
        db.execute("UPDATE documents SET status='pending' WHERE docket='61586764' AND status='not_qualified'")
base=json.loads(pathlib.Path('/etc/claim-engine/worker-config.json').read_text())
if base.get('courtlistener_secret_arn') != SECRET or base.get('bucket') != BUCKET:
    raise RuntimeError('Host configuration targets another secret or bucket')
base.update(acquisition_enabled=True,notification_ready=True,supervised_pilot_approved=True,
            source_retention={'scope':'supervised pilot only','private':True,'automatic_deletion':False},
            verified_api_limits=[4,20,30],release_commit=RELEASE)
base['limits'].update(requests_per_minute=4,requests_per_hour=20,requests_per_rolling_day=30)
config=pathlib.Path('/etc/claim-engine/cloudshell-pilot.json')
config.write_text(json.dumps(base,indent=2)+'\n')
user=pwd.getpwnam('claim-engine')
os.chown(config,0,user.pw_gid);os.chmod(config,0o640)
queue=pathlib.Path('/etc/claim-engine/cloudshell-pilot-candidates.jsonl')
queue.write_text(json.dumps({'docket_id':'61586764','recap_resolvable':True,'qualification':'UNVERIFIED_PUBLIC_METADATA_LEAD'})+'\n')
os.chown(queue,0,user.pw_gid);os.chmod(queue,0o640)
unit=''' + '"""' + r'''[Unit]
Description=Claim Engine single supervised CloudShell pilot
After=network-online.target
Wants=network-online.target
RequiresMountsFor=/var/lib/claim-engine
ConditionPathExists=/etc/claim-engine/CLOUDSHELL_PILOT_APPROVED
[Service]
Type=exec
User=claim-engine
Group=claim-engine
WorkingDirectory=/opt/claim-engine
ExecStart=/usr/bin/python3 -m pipeline.unattended.worker --config /etc/claim-engine/cloudshell-pilot.json --data /var/lib/claim-engine --candidates /etc/claim-engine/cloudshell-pilot-candidates.jsonl --allow-acquisition --supervised-pilot-seconds 1200
ExecStopPost=+/bin/sh -c 'rm -f /etc/claim-engine/CLOUDSHELL_PILOT_APPROVED; /usr/sbin/shutdown -h now'
RuntimeMaxSec=25min
TimeoutStopSec=180
KillMode=control-group
Restart=no
UMask=0077
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes
ReadWritePaths=/var/lib/claim-engine
MemoryMax=1500M
CPUQuota=150%
LimitCORE=0
StandardOutput=journal
StandardError=journal
''' + '"""' + r'''
pathlib.Path('/etc/systemd/system/claim-engine-cloudshell-pilot.service').write_text(unit)
subprocess.run(['systemctl','daemon-reload'],check=True)
subprocess.run(['systemd-analyze','verify','/etc/systemd/system/claim-engine-cloudshell-pilot.service'],check=True,capture_output=True)
pathlib.Path('/etc/claim-engine/CLOUDSHELL_PILOT_APPROVED').touch(mode=0o600)
subprocess.run(['systemctl','start','--no-block','claim-engine-cloudshell-pilot.service'],check=True)
print('BOUNDED_PILOT_STARTED; service not enabled at boot; token remains in Secrets Manager')
'''


def stop_and_verify(ec2):
    state=ec2.describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]['State']['Name']
    if state != 'stopped':
        ec2.stop_instances(InstanceIds=[INSTANCE])
    for _ in range(60):
        state=ec2.describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]['State']['Name']
        if state == 'stopped': return True
        time.sleep(5)
    return False


def activate(clients):
    if not EXPECTED_BLOBS: raise RuntimeError('Unpackaged script: code integrity pins missing')
    print(json.dumps(preflight(clients),indent=2),flush=True)
    scheduler=clients['scheduler'];iam=clients['iam']
    unique=uuid.uuid4().hex[:10]
    name='claim-engine-cloudshell-cutoff-'+unique
    role_name='claim-engine-pilot-cutoff-'+unique
    trust={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'scheduler.amazonaws.com'},
           'Action':'sts:AssumeRole','Condition':{'StringEquals':{'aws:SourceAccount':ACCOUNT}}}]}
    role=iam.create_role(RoleName=role_name,AssumeRolePolicyDocument=json.dumps(trust),
                         Description='Single-worker stop-only pilot cutoff')['Role']['Arn']
    policy={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Action':'ec2:StopInstances',
            'Resource':f'arn:aws:ec2:{REGION}:{ACCOUNT}:instance/{INSTANCE}'}]}
    iam.put_role_policy(RoleName=role_name,PolicyName='StopOnly',PolicyDocument=json.dumps(policy))
    started=False;armed=False;stopped=False;report=None
    start=time.time()
    try:
        when=(datetime.now(timezone.utc)+timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M:%S')
        # IAM propagation is eventually consistent; do not start before cutoff is accepted.
        for attempt in range(12):
            try:
                scheduler.create_schedule(Name=name,GroupName='default',State='ENABLED',
                    ScheduleExpression=f'at({when})',ScheduleExpressionTimezone='UTC',
                    FlexibleTimeWindow={'Mode':'OFF'},ActionAfterCompletion='DELETE',
                    Target={'Arn':'arn:aws:scheduler:::aws-sdk:ec2:stopInstances','RoleArn':role,
                            'Input':json.dumps({'InstanceIds':[INSTANCE]}),
                            'RetryPolicy':{'MaximumEventAgeInSeconds':300,'MaximumRetryAttempts':2}})
                armed=True;break
            except Exception as exc:
                code=getattr(exc,'response',{}).get('Error',{}).get('Code')
                if code != 'ValidationException' or attempt == 11:raise
                time.sleep(5)
        if not armed:raise RuntimeError('Independent stop cutoff not armed')
        print('Independent stop cutoff armed for '+when+' UTC',flush=True)
        clients['sns'].publish(TopicArn=TOPIC,Subject='Claim Engine supervised pilot starting',
            Message='A single-docket pilot is starting. Runtime: 20 minutes; service cap: 25 minutes; independent EC2 stop: 30 minutes. Overnight schedules remain disabled.')
        started=True
        clients['ec2'].start_instances(InstanceIds=[INSTANCE])
        for _ in range(60):
            rows=clients['ssm'].describe_instance_information(Filters=[{'Key':'InstanceIds','Values':[INSTANCE]}])['InstanceInformationList']
            if rows and rows[0]['PingStatus']=='Online':break
            time.sleep(5)
        else:raise RuntimeError('SSM did not become online within five minutes')
        header='\n'.join(k+' = '+repr(v) for k,v in {
            'VOLUME_UUID':VOLUME_UUID,'EXPECTED_BLOBS':EXPECTED_BLOBS,'SECRET':SECRET,'BUCKET':BUCKET,'RELEASE':RELEASE,
            'QUALIFICATION_OLD_BLOB':QUALIFICATION_OLD_BLOB,'QUALIFICATION_PATCH':QUALIFICATION_PATCH}.items())+'\n'
        encoded=base64.b64encode((header+host_program()).encode()).decode()
        command="python3 - <<'PY'\nimport base64\nexec(compile(base64.b64decode("+repr(encoded)+"),'<reviewed-pilot>','exec'))\nPY"
        response=clients['ssm'].send_command(InstanceIds=[INSTANCE],DocumentName='AWS-RunShellScript',
            Parameters={'commands':[command],'executionTimeout':['180']},TimeoutSeconds=240,
            Comment='Activate existing bounded pilot without retrieving secrets in CloudShell')
        command_id=response['Command']['CommandId']
        for _ in range(48):
            try:inv=clients['ssm'].get_command_invocation(CommandId=command_id,InstanceId=INSTANCE)
            except clients['ssm'].exceptions.InvocationDoesNotExist:time.sleep(5);continue
            if inv['Status']=='Success':break
            if inv['Status'] in ('Failed','Cancelled','TimedOut'):
                raise RuntimeError('Host readiness/start failed. Inspect SSM command '+command_id+'; no secret is in the command.')
            time.sleep(5)
        else:raise RuntimeError('SSM activation did not finish within four minutes')
        print('Pilot started. Waiting for a real report; keep CloudShell open. No browser login needed.',flush=True)
        while time.time()-start < 28*60:
            candidates=[]
            for page in clients['s3'].get_paginator('list_objects_v2').paginate(Bucket=BUCKET,Prefix='reports/pilot-'):
                candidates.extend(x for x in page.get('Contents',[]) if x['LastModified'].timestamp()>=start)
            if candidates:
                newest=max(candidates,key=lambda x:x['LastModified'])
                data=json.loads(clients['s3'].get_object(Bucket=BUCKET,Key=newest['Key'])['Body'].read())
                if data.get('started',0)>=start and data.get('release_commit')==RELEASE:
                    report=data;break
            time.sleep(15)
        if report is None:raise RuntimeError('No fresh pilot report received; worker will be stopped')
        manifest=json.loads(clients['s3'].get_object(Bucket=BUCKET,Key='checkpoints/latest.json')['Body'].read())
        checkpoint=clients['s3'].get_object(Bucket=BUCKET,Key='checkpoints/latest.sqlite')['Body'].read()
        if hashlib.sha256(checkpoint).hexdigest()!=manifest['sha256'] or manifest['sha256']!=report.get('checkpoint_sha256'):
            raise RuntimeError('Pilot checkpoint/report hash mismatch')
        result={k:report.get(k) for k in ['run_id','status','counts','backlog_documents','requests_24h','document_statuses','candidate_statuses','release_commit']}
        Path('claim-engine-pilot-result.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2),flush=True)
        counts=report.get('counts',{})
        passed=(report.get('status')=='success' and counts.get('downloaded',0)>0
                and counts.get('fully_read',0)>0 and counts.get('failed',0)==0
                and counts.get('partial',0)==0 and report.get('backlog_documents')==0)
        clients['sns'].publish(TopicArn=TOPIC,Subject='Claim Engine pilot '+('passed' if passed else 'needs review'),
                              Message=json.dumps(result,indent=2))
        if not passed:raise RuntimeError('Pilot did not meet live acquisition acceptance criteria; overnight schedules remain disabled')
        print('LIVE PILOT PASSED. Overnight schedules remain disabled; controller concurrency/retention must be resolved separately.',flush=True)
    finally:
        if started:
            stopped=stop_and_verify(clients['ec2'])
            print('Worker stopped and verified.' if stopped else 'STOP NOT CONFIRMED; independent cutoff remains armed.',flush=True)
        if (not started) or stopped:
            if armed:
                try:scheduler.delete_schedule(Name=name,GroupName='default')
                except scheduler.exceptions.ResourceNotFoundException:pass
            iam.delete_role_policy(RoleName=role_name,PolicyName='StopOnly')
            iam.delete_role(RoleName=role_name)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--account',required=True,help='Expected AWS account ID')
    parser.add_argument('--email',required=True,help='Previously confirmed SNS email')
    parser.add_argument('--volume-uuid',required=True,help='Previously verified data filesystem UUID')
    parser.add_argument('--stack',default='claim-engine-pilot')
    parser.add_argument('--run-pilot',action='store_true',help='Run the authorized existing worker once; incurs bounded AWS usage')
    args=parser.parse_args()
    import boto3
    clients={name:boto3.client(name,region_name=REGION) for name in
             ['sts','cloudformation','ec2','sns','secretsmanager','s3','ssm','scheduler','iam']}
    load_targets(clients,args.account,args.email,args.volume_uuid,args.stack)
    if args.run_pilot:activate(clients)
    else:print(json.dumps(preflight(clients),indent=2))


if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:
        print('Interrupted; inspect the stop confirmation above. Never assume an instance stopped.',file=sys.stderr);sys.exit(130)
    except Exception as exc:
        # AWS exception messages may contain request details: disclose codes, not response bodies.
        if hasattr(exc,'response'):
            print('AWS check failed: '+exc.response.get('Error',{}).get('Code','Unknown')+'; no credentials printed.',file=sys.stderr)
        else:print(str(exc),file=sys.stderr)
        sys.exit(1)
