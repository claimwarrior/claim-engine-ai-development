import importlib.util
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
import hashlib

PATH = Path(__file__).resolve().parents[1] / 'deployment' / 'cloudshell_activate.py'


class CloudShellActivation(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location('cloudshell_activation', PATH)
        self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.m)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.m.ROOT = Path(self.tmp.name)
        self.m.JOURNAL = self.m.ROOT / 'progress.json'
        self.m.state = {}
        self.db = self.m.ROOT / 'fixture.sqlite'
        with sqlite3.connect(self.db) as c:
            c.execute('create table documents (sha text, status text)')
            c.execute("insert into documents values ('document-hash', 'complete')")
        digest = hashlib.sha256(self.db.read_bytes()).hexdigest()
        self.counts = dict(accepted=1, downloaded=1, fully_read=1, partial=0, failed=0)
        self.report = dict(run_id='pilot-fixture', release_commit=self.m.RELEASE,
                           status='success', counts=self.counts.copy(), finished=2000,
                           backlog_documents=0, requests_24h=5, checkpoint_sha256=digest)
        self.heartbeat = dict(run_id='pilot-fixture', status='success',
                              counts=self.counts.copy(), heartbeat=2001)
        self.manifest = dict(schema_version=2, sha256=digest)
        self.current = {'State': {'Name': 'stopped'},
                        'StateReason': {'Code': 'Client.InstanceInitiatedShutdown'}}

    def verify(self):
        def aws(*args):
            if args[:2] == ('s3api', 'head-object'):
                return {'ContentLength': self.db.stat().st_size}
            if args[:2] == ('s3api', 'get-object'):
                shutil.copyfile(self.db, args[-1])
                return {}
            raise AssertionError('unexpected AWS operation: ' + repr(args[:2]))
        def s3(key):
            return self.heartbeat if key.endswith('heartbeat.json') else self.manifest
        with patch.object(self.m, 'aws', side_effect=aws), \
                patch.object(self.m, 's3_json', side_effect=s3), \
                patch.object(self.m, 'instance', return_value=self.current), \
                patch('builtins.print'):
            self.m.verify_pilot(self.report)

    def test_success_requires_real_checkpoint_inventory_and_automatic_stop(self):
        self.verify()
        self.assertEqual(self.m.state['acquired_documents_total'], 1)
        self.assertEqual(self.m.state['complete_documents_total'], 1)
        self.assertTrue(self.m.state['automatic_shutdown_verified'])

    def test_zero_downloads_cannot_enable_schedules(self):
        self.report['counts']['downloaded'] = 0
        with self.assertRaisesRegex(self.m.CheckFailed, 'no confirmed newly downloaded'):
            self.verify()

    def test_failed_or_partial_pilot_is_rejected(self):
        for status in ('partial', 'limited', 'authentication_failed', 'failed'):
            with self.subTest(status=status):
                self.report['status'] = status
                with self.assertRaisesRegex(self.m.CheckFailed, 'pilot status'):
                    self.verify()

    def test_heartbeat_must_substantiate_report(self):
        self.heartbeat['counts']['fully_read'] = 0
        with self.assertRaisesRegex(self.m.CheckFailed, 'heartbeat status/counts'):
            self.verify()

    def test_api_or_manual_stop_is_not_automatic_shutdown_proof(self):
        self.current['StateReason']['Code'] = 'Client.UserInitiatedShutdown'
        with self.assertRaisesRegex(self.m.CheckFailed, 'automatic shutdown not proven'):
            self.verify()

    def test_wrong_checkpoint_fails_closed(self):
        self.manifest['sha256'] = 'wrong'
        with self.assertRaisesRegex(self.m.CheckFailed, 'SHA-256 do not match'):
            self.verify()

    def test_database_counts_must_substantiate_acquisition(self):
        with sqlite3.connect(self.db) as c:
            c.execute('delete from documents')
        digest = hashlib.sha256(self.db.read_bytes()).hexdigest()
        self.manifest['sha256'] = self.report['checkpoint_sha256'] = digest
        with self.assertRaisesRegex(self.m.CheckFailed, 'inventory cannot substantiate'):
            self.verify()

    def test_wrong_account_does_not_touch_deployment(self):
        with patch.object(self.m, 'aws', return_value={'Account': 'wrong'}) as aws:
            with self.assertRaisesRegex(self.m.CheckFailed, 'wrong AWS account'):
                self.m.activate()
        self.assertEqual(aws.call_count, 1)

    def test_unconfirmed_email_does_not_touch_deployment(self):
        def aws(*args):
            if args[0] == 'sts':
                return {'Account': self.m.ACCOUNT}
            return {'Subscriptions': [{'Endpoint': 'ceo@claimwarriors.com',
                                       'SubscriptionArn': 'PendingConfirmation'}]}
        with patch.object(self.m, 'aws', side_effect=aws) as calls:
            with self.assertRaisesRegex(self.m.CheckFailed, 'not confirmed'):
                self.m.activate()
        self.assertEqual(calls.call_count, 2)

    def test_quota_rejection_never_enables_a_schedule_or_restarts_a_passed_pilot(self):
        actions = []
        def aws(*args):
            actions.append(args[:2])
            if args[0] == 'sts':
                return {'Account': self.m.ACCOUNT}
            if args[0] == 'sns':
                return {'Subscriptions': [{'Endpoint': 'ceo@claimwarriors.com',
                                           'SubscriptionArn': self.m.TOPIC + ':confirmed'}]}
            if args[:2] == ('lambda', 'put-function-concurrency'):
                raise self.m.APIError('InvalidParameterValueException: unreserved concurrency minimum')
            raise AssertionError(args)
        with patch.object(self.m, 'aws', side_effect=aws), \
                patch.object(self.m, 'schedule_map', return_value={k:k for k in self.m.LOGICAL_SCHEDULES}), \
                patch.object(self.m, 'set_schedule') as schedule, \
                patch.object(self.m, 'set_ready'), \
                patch.object(self.m, 'reports', return_value=[self.report]), \
                patch.object(self.m, 'verify_pilot'), \
                patch.object(self.m, 'remove_cutoff'), \
                patch.object(self.m, 'remote') as remote:
            with self.assertRaisesRegex(self.m.APIError, 'unreserved concurrency minimum'):
                self.m.activate()
        self.assertTrue(all(call.args[1] is False for call in schedule.call_args_list))
        remote.assert_not_called()



if __name__ == '__main__':
    unittest.main()
