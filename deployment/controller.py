"""Lambda control plane. Unit-test with fake clients; imports do not contact AWS.

Starts are serialized by S3's atomic IfNoneMatch admission for the local date, not
by Lambda reserved concurrency. Each admission reserves eight hours before start.
All simultaneous start invocations in the admitted window target the same key;
only the conditional-write winner can start the instance. A failed start keeps its
reservation. Account concurrency may remain at its existing low quota.
"""
from datetime import datetime, timezone
import json
import os
from zoneinfo import ZoneInfo

ZONE=ZoneInfo('America/Los_Angeles')


def handle(event, *, s3, ec2, sns, bucket, instance, topic, now, ready=False,
           hourly_rate=0.0882, fixed_allowance=13.30):
    local=now.astimezone(ZONE)
    action=event['action']
    def get(key):
        try:
            return json.loads(s3.get_object(Bucket=bucket,Key=key)['Body'].read())
        except Exception as e:
            code=getattr(e,'response',{}).get('Error',{}).get('Code')
            if code in ('NoSuchKey','404'): return None
            raise
    def notify(message):
        sns.publish(TopicArn=topic,Subject='Claim Engine '+message[:60],Message=message)
    def running():
        rows=ec2.describe_instances(InstanceIds=[instance])['Reservations']
        return rows[0]['Instances'][0]['State']['Name']=='running'
    if action=='start':
        if not ready or local.hour!=22 or local.minute>15:
            return {'status':'not_admitted'}
        day=local.date().isoformat(); prefix='control/admissions/'+day[:7]+'/'
        objects=[]; token=None
        while True:
            args={'Bucket':bucket,'Prefix':prefix}
            if token: args['ContinuationToken']=token
            page=s3.list_objects_v2(**args); objects.extend(page.get('Contents',[]))
            token=page.get('NextContinuationToken')
            if not token: break
        hours=8*(len(objects)+1)
        if hours>248 or fixed_allowance+hours*hourly_rate>40:
            notify('Start refused: monthly allocation exhausted')
            return {'status':'budget_refused'}
        if running():
            notify('Start refused: worker already running')
            return {'status':'already_running'}
        try:
            s3.put_object(Bucket=bucket,Key=prefix+day+'.json',IfNoneMatch='*',
                          Body=json.dumps({'at':now.timestamp(),'reserved_hours':8}).encode())
        except Exception as e:
            if getattr(e,'response',{}).get('Error',{}).get('Code') in ('PreconditionFailed','412'):
                return {'status':'duplicate'}
            raise
        ec2.start_instances(InstanceIds=[instance])
        return {'status':'start_requested'}
    if action=='cutoff':
        ec2.stop_instances(InstanceIds=[instance])
        return {'status':'stop_requested'}
    if action=='watchdog':
        active=running()
        outside=6<=local.hour<22
        heartbeat=get('control/heartbeat.json')
        # Before the first heartbeat allow 10 minutes from scheduled admission.
        expected=local.replace(hour=22,minute=0,second=0,microsecond=0)
        if local.hour<6:
            from datetime import timedelta
            expected-=timedelta(days=1)
        grace=now.timestamp()-expected.timestamp()<600
        stale=not heartbeat or now.timestamp()-heartbeat.get('heartbeat',0)>600
        if active and (outside or (stale and not grace)):
            ec2.stop_instances(InstanceIds=[instance]); notify('Watchdog stopped worker: outside window or stale heartbeat')
            return {'status':'watchdog_stop'}
        if not active and not outside and not grace:
            # A finished report is an expected early shutdown; missing report is a missed run.
            if not get('reports/'+expected.date().isoformat()+'.json'):
                key='control/missed/'+expected.date().isoformat()+'.json'
                try:
                    s3.put_object(Bucket=bucket,Key=key,Body=b'{}',IfNoneMatch='*')
                    notify('Worker missed run or exited without a report')
                except Exception as e:
                    if getattr(e,'response',{}).get('Error',{}).get('Code') not in ('PreconditionFailed','412'): raise
        if heartbeat and heartbeat.get('status') in ('failed','authentication_failed','partial'):
            key='control/alerted/'+heartbeat['run_id']+'.json'
            try:
                s3.put_object(Bucket=bucket,Key=key,Body=b'{}',IfNoneMatch='*')
                notify('Worker failure: '+heartbeat['status'])
            except Exception as e:
                if getattr(e,'response',{}).get('Error',{}).get('Code') not in ('PreconditionFailed','412'): raise
        return {'status':'checked'}
    if action=='morning':
        from datetime import timedelta
        day=(local.date()-timedelta(days=1)).isoformat()
        report=get('reports/'+day+'.json') or {'status':'MISSED_RUN','run_id':day}
        report['observed_running']=running()
        if report['observed_running']:
            ec2.stop_instances(InstanceIds=[instance])
        notify('Morning report '+json.dumps(report,sort_keys=True))
        return report
    raise ValueError('unknown controller action')


def lambda_handler(event, context):
    import boto3
    return handle(event,s3=boto3.client('s3'),ec2=boto3.client('ec2'),sns=boto3.client('sns'),
                  bucket=os.environ['BUCKET'],instance=os.environ['INSTANCE'],topic=os.environ['TOPIC'],
                  now=datetime.now(timezone.utc),ready=os.environ.get('READY')=='true')
