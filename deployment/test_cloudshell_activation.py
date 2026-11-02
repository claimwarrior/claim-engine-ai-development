"""Offline checks for the CloudShell launcher's safety gates; no AWS calls."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock

spec=importlib.util.spec_from_file_location('launcher',Path(__file__).with_name('activate-existing-pilot.py'))
launcher=importlib.util.module_from_spec(spec);spec.loader.exec_module(launcher)
launcher.ACCOUNT='111111111111';launcher.INSTANCE='i-fixture';launcher.VOLUME='vol-fixture'
launcher.EMAIL='fixture@example.invalid';launcher.SECRET='arn:aws:secretsmanager:us-east-2:111111111111:secret:fixture'
launcher.BUCKET='fixture';launcher.TOPIC='arn:aws:sns:us-east-2:111111111111:fixture'


def clients():
    c={n:Mock() for n in ['sts','cloudformation','ec2','sns','secretsmanager','s3','scheduler','iam']}
    c['sts'].get_caller_identity.return_value={'Account':launcher.ACCOUNT}
    c['cloudformation'].describe_stack_resources.return_value={'StackResources':[
        {'LogicalResourceId':'Worker','ResourceType':'AWS::EC2::Instance','PhysicalResourceId':launcher.INSTANCE},
        {'LogicalResourceId':'StartSchedule','ResourceType':'AWS::Scheduler::Schedule','PhysicalResourceId':'pilot-start'}]}
    c['ec2'].describe_instances.return_value={'Reservations':[{'Instances':[{
        'InstanceType':'t3.small','State':{'Name':'stopped'},'MetadataOptions':{'HttpTokens':'required'}}]}]}
    c['ec2'].describe_volumes.return_value={'Volumes':[{'Encrypted':True,'Attachments':[{
        'InstanceId':launcher.INSTANCE,'State':'attached'}]}]}
    c['sns'].get_paginator.return_value.paginate.return_value=[{'Subscriptions':[{
        'Protocol':'email','Endpoint':launcher.EMAIL,'SubscriptionArn':'arn:aws:sns:confirmed'}]}]
    c['secretsmanager'].describe_secret.return_value={'ARN':launcher.SECRET}
    c['scheduler'].get_schedule.return_value={'State':'DISABLED'}
    return c


class Safety(unittest.TestCase):
    def test_read_only_preflight_does_not_start_or_read_secret(self):
        c=clients();result=launcher.preflight(c)
        self.assertTrue(result['sns_confirmed'])
        c['ec2'].start_instances.assert_not_called()
        c['secretsmanager'].get_secret_value.assert_not_called()
        c['scheduler'].create_schedule.assert_not_called()

    def test_wrong_account_stops_before_resource_calls(self):
        c=clients();c['sts'].get_caller_identity.return_value={'Account':'other'}
        with self.assertRaisesRegex(RuntimeError,'Wrong AWS account'):launcher.preflight(c)
        c['cloudformation'].describe_stack_resources.assert_not_called()

    def test_pending_email_prevents_compute(self):
        c=clients();c['sns'].get_paginator.return_value.paginate.return_value=[{'Subscriptions':[{
            'Protocol':'email','Endpoint':launcher.EMAIL,'SubscriptionArn':'PendingConfirmation'}]}]
        with self.assertRaisesRegex(RuntimeError,'not confirmed'):launcher.preflight(c)
        c['ec2'].start_instances.assert_not_called()

    def test_existing_running_worker_not_interrupted(self):
        c=clients();c['ec2'].describe_instances.return_value['Reservations'][0]['Instances'][0]['State']['Name']='running'
        with self.assertRaisesRegex(RuntimeError,'Expected stopped'):launcher.preflight(c)
        c['ec2'].stop_instances.assert_not_called()

    def test_active_overnight_schedule_prevents_overlap(self):
        c=clients();c['scheduler'].get_schedule.return_value={'State':'ENABLED'}
        with self.assertRaisesRegex(RuntimeError,'already active'):launcher.preflight(c)

    def test_host_program_parses_and_pins_no_secret_value(self):
        compile(launcher.host_program(),'<host>','exec')
        self.assertIn('ConditionPathExists=/etc/claim-engine/CLOUDSHELL_PILOT_APPROVED',launcher.host_program())
        self.assertNotIn('get_secret_value',launcher.host_program())
        self.assertEqual(len(launcher.EXPECTED_BLOBS),10)

    def test_stopped_instance_needs_no_stop_call(self):
        c=clients();self.assertTrue(launcher.stop_and_verify(c['ec2']))
        c['ec2'].stop_instances.assert_not_called()


if __name__=='__main__':unittest.main()
