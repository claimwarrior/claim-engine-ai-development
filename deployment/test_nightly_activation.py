"""Offline concurrency, rollback and activation-gate tests. No live AWS calls."""
import base64
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import threading
import tempfile
from contextlib import chdir
import unittest
from unittest.mock import Mock, patch
from zoneinfo import ZoneInfo

ROOT=Path(__file__).parent
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
night=load('night',ROOT/'activate-overnight.py')
control=load('nightcontrol',ROOT/'controller.py')

class ConditionalFailure(Exception):
    response={'Error':{'Code':'PreconditionFailed'}}
class AtomicS3:
    def __init__(self):self.data={};self.lock=threading.Lock()
    def list_objects_v2(self,**kwargs):
        with self.lock:return {'Contents':[{'Key':k} for k in self.data if k.startswith(kwargs['Prefix'])]}
    def put_object(self,**kwargs):
        with self.lock:
            if kwargs.get('IfNoneMatch')=='*' and kwargs['Key'] in self.data:raise ConditionalFailure()
            self.data[kwargs['Key']]=kwargs['Body']
class EC2:
    def __init__(self):self.starts=0;self.lock=threading.Lock()
    def describe_instances(self,**kwargs):
        # Even simultaneous invocations that all observe "stopped" must admit only one.
        return {'Reservations':[{'Instances':[{'State':{'Name':'stopped'}}]}]}
    def start_instances(self,**kwargs):
        with self.lock:self.starts+=1

class NightlySafety(unittest.TestCase):
    def test_fifty_simultaneous_starts_admit_only_one(self):
        s3=AtomicS3();ec2=EC2();sns=Mock();now=datetime(2026,10,24,22,tzinfo=ZoneInfo('America/Los_Angeles'))
        def start(_):return control.handle({'action':'start'},s3=s3,ec2=ec2,sns=sns,bucket='b',instance='i',topic='t',now=now,ready=True)
        with ThreadPoolExecutor(max_workers=20) as pool:results=list(pool.map(start,range(50)))
        self.assertEqual(ec2.starts,1)
        self.assertEqual(sum(r['status']=='start_requested' for r in results),1)
        self.assertEqual(len(s3.data),1)

    def test_monthly_reservations_remain_bounded_without_reserved_slot(self):
        s3=AtomicS3();ec2=EC2();sns=Mock()
        for day in range(1,32):
            now=datetime(2026,10,day,22,tzinfo=ZoneInfo('America/Los_Angeles'))
            for _ in range(3):control.handle({'action':'start'},s3=s3,ec2=ec2,sns=sns,bucket='b',instance='i',topic='t',now=now,ready=True)
        self.assertEqual(ec2.starts,31)
        self.assertEqual(len(s3.data)*8,248)

    def test_ready_false_still_refuses_start(self):
        ec2=EC2()
        result=control.handle({'action':'start'},s3=AtomicS3(),ec2=ec2,sns=Mock(),bucket='b',instance='i',topic='t',
            now=datetime(2026,10,24,22,tzinfo=ZoneInfo('America/Los_Angeles')),ready=False)
        self.assertEqual(result['status'],'not_admitted');self.assertEqual(ec2.starts,0)

    def test_embedded_controller_matches_reviewed_code(self):
        code=base64.b64decode(night.NIGHTLY_CONTROLLER)
        self.assertEqual(hashlib.sha256(code).hexdigest(),night.NIGHTLY_CONTROLLER_SHA256)
        self.assertEqual(code,(ROOT/'controller.py').read_bytes())
        compile(night.nightly_host_program(),'<nightly-host>','exec')

    def test_schedule_update_strips_immutable_response_fields(self):
        client=Mock();item={'Name':'test','GroupName':'default','Arn':'do-not-send','CreationDate':'do-not-send',
            'ScheduleExpression':'cron(0 22 * * ? *)','State':'DISABLED','FlexibleTimeWindow':{'Mode':'OFF'},'Target':{'Arn':'function'}}
        night.update_schedule(client,item,enabled=True)
        args=client.update_schedule.call_args.kwargs
        self.assertNotIn('Arn',args);self.assertNotIn('CreationDate',args);self.assertEqual(args['State'],'ENABLED')
        self.assertEqual(item['State'],'DISABLED')

    def test_failed_live_pilot_prevents_iam_and_compute(self):
        c={k:Mock() for k in ['s3','iam','ec2']}
        c['s3'].get_paginator.return_value.paginate.return_value=[{'Contents':[{'Key':'report','LastModified':datetime.now()}]}]
        c['s3'].get_object.return_value={'Body':io.BytesIO(json.dumps({'status':'success','counts':{'downloaded':0}}).encode())}
        with patch.object(night,'preflight',return_value={'checked':True}):
            with self.assertRaisesRegex(RuntimeError,'did not pass'):night.enable_overnight(c)
        c['iam'].create_role.assert_not_called();c['ec2'].start_instances.assert_not_called()

    def test_ssm_failure_rolls_back_schedules_and_stops_worker(self):
        night.ACCOUNT='111111111111';night.INSTANCE='i-fixture';night.BUCKET='bucket';night.TOPIC='topic'
        c={k:Mock() for k in ['s3','iam','ec2','ssm','cloudformation','lambda','scheduler']}
        now=datetime.now()
        report={'status':'success','release_commit':night.RELEASE,'finished':now.timestamp(),
            'counts':{'downloaded':1,'fully_read':1,'failed':0,'partial':0},'backlog_documents':0}
        c['s3'].get_paginator.return_value.paginate.return_value=[{'Contents':[{'Key':'report','LastModified':now}]}]
        c['s3'].get_object.return_value={'Body':io.BytesIO(json.dumps(report).encode())}
        c['cloudformation'].describe_stack_resources.return_value={'StackResources':[
            {'LogicalResourceId':n,'PhysicalResourceId':n} for n in ['Controller','ControlRole','StartSchedule','StopSchedule','MorningSchedule','WatchdogSchedule']]}
        def schedule(**kwargs):
            name=kwargs['Name'];expr,action={'StartSchedule':('cron(0 22 * * ? *)','start'),
                'StopSchedule':('cron(0 6 * * ? *)','cutoff'),'MorningSchedule':('cron(0 7 * * ? *)','morning'),
                'WatchdogSchedule':('rate(5 minutes)','watchdog')}[name]
            return {'Name':name,'GroupName':'default','State':'DISABLED','ScheduleExpression':expr,
                'ScheduleExpressionTimezone':'America/Los_Angeles','Target':{'Input':json.dumps({'action':action})},'FlexibleTimeWindow':{'Mode':'OFF'}}
        c['scheduler'].get_schedule.side_effect=schedule
        c['lambda'].get_function_configuration.return_value={'Environment':{'Variables':{'INSTANCE':'i-fixture','BUCKET':'bucket'}}}
        c['lambda'].get_account_settings.return_value={'AccountLimit':{'ConcurrentExecutions':10}}
        c['iam'].create_role.return_value={'Role':{'Arn':'fixture-role'}}
        c['ssm'].describe_instance_information.return_value={'InstanceInformationList':[]}
        with patch.object(night,'preflight',return_value={'checked':True}),patch.object(night.time,'sleep'),patch.object(night,'stop_and_verify',return_value=True) as stop:
            with self.assertRaisesRegex(RuntimeError,'SSM did not become online'):night.enable_overnight(c)
            stop.assert_called_once_with(c['ec2'])
        self.assertEqual(c['scheduler'].update_schedule.call_count,4)
        self.assertTrue(all(call.kwargs['State']=='DISABLED' for call in c['scheduler'].update_schedule.call_args_list))
        self.assertEqual(c['lambda'].update_function_configuration.call_args.kwargs['Environment']['Variables']['READY'],'false')

    def test_success_enables_start_last_and_verifies_states(self):
        night.ACCOUNT='111111111111';night.INSTANCE='i-fixture';night.BUCKET='bucket';night.TOPIC='topic'
        c={k:Mock() for k in ['s3','iam','ec2','ssm','cloudformation','lambda','scheduler','sns']}
        now=datetime.now()
        report={'status':'success','release_commit':night.RELEASE,'finished':now.timestamp(),
            'counts':{'downloaded':2,'fully_read':2,'failed':0,'partial':0},'backlog_documents':0}
        c['s3'].get_paginator.return_value.paginate.return_value=[{'Contents':[{'Key':'report','LastModified':now}]}]
        c['s3'].get_object.return_value={'Body':io.BytesIO(json.dumps(report).encode())}
        names=['Controller','ControlRole','StartSchedule','StopSchedule','MorningSchedule','WatchdogSchedule']
        c['cloudformation'].describe_stack_resources.return_value={'StackResources':[{'LogicalResourceId':n,'PhysicalResourceId':n} for n in names]}
        live={}
        for name,(expr,action) in {'StartSchedule':('cron(0 22 * * ? *)','start'),
            'StopSchedule':('cron(0 6 * * ? *)','cutoff'),'MorningSchedule':('cron(0 7 * * ? *)','morning'),
            'WatchdogSchedule':('rate(5 minutes)','watchdog')}.items():
            live[name]={'Name':name,'GroupName':'default','State':'DISABLED','ScheduleExpression':expr,
                'ScheduleExpressionTimezone':'America/Los_Angeles','Target':{'Input':json.dumps({'action':action})},'FlexibleTimeWindow':{'Mode':'OFF'}}
        c['scheduler'].get_schedule.side_effect=lambda **kw:dict(live[kw['Name']])
        def update(**kwargs):live[kwargs['Name']]=dict(kwargs)
        c['scheduler'].update_schedule.side_effect=update
        cfg={'Environment':{'Variables':{'INSTANCE':'i-fixture','BUCKET':'bucket','READY':'false'}}}
        c['lambda'].get_function_configuration.side_effect=lambda **kw:dict(cfg)
        c['lambda'].get_account_settings.return_value={'AccountLimit':{'ConcurrentExecutions':10}}
        def code(**kw):cfg['CodeSha256']=base64.b64encode(hashlib.sha256(kw['ZipFile']).digest()).decode()
        def config(**kw):cfg['Environment']=kw['Environment']
        c['lambda'].update_function_code.side_effect=code;c['lambda'].update_function_configuration.side_effect=config
        c['lambda'].invoke.return_value={'Payload':io.BytesIO(b'{"status":"stop_requested"}')}
        c['lambda'].get_function_concurrency.return_value={}
        c['iam'].create_role.return_value={'Role':{'Arn':'fixture-role'}}
        c['ssm'].describe_instance_information.return_value={'InstanceInformationList':[{'PingStatus':'Online'}]}
        c['ssm'].send_command.return_value={'Command':{'CommandId':'fixture-command'}}
        c['ssm'].get_command_invocation.return_value={'Status':'Success'}
        with tempfile.TemporaryDirectory() as temp, chdir(temp), patch.object(night,'preflight',return_value={'checked':True}),patch.object(night,'stop_and_verify',return_value=True):
            night.enable_overnight(c)
            result=json.loads(Path('claim-engine-overnight-activation.json').read_text())
        self.assertTrue(result['overnight_scheduling_active'])
        self.assertEqual(c['scheduler'].update_schedule.call_args_list[-1].kwargs['Name'],'StartSchedule')
        self.assertTrue(all(s['State']=='ENABLED' for s in live.values()))
        c['lambda'].delete_function_concurrency.assert_called_once()

if __name__=='__main__':unittest.main()
