"""Quota pause/resume across restarts, without real HTTP or AWS requests."""
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock
import urllib.error
from pipeline.unattended.state import State,LimitReached
from pipeline.unattended.continuous import next_action,limits_for
from pipeline.unattended.http import Client


class ContinuousQuota(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/'state.sqlite';self.now=[1000]
        self.s=State(self.path,clock=lambda:self.now[0]);self.s.seed([{'docket_id':'fixture','recap_resolvable':True}])
        self.config={'verified_api_limits':[20,250,1000]}
    def tearDown(self):self.s.close();self.tmp.cleanup()

    def test_keep_shared_account_headroom(self):
        self.assertEqual(limits_for(self.config),(16,200,900))
        self.assertEqual(limits_for({'verified_api_limits':[2,10,20]}),(2,10,20))

    def test_minute_wait_automatically_becomes_acquire(self):
        for _ in range(16):self.s.reserve_request((16,200,900))
        action,wake=next_action(self.s,self.config,self.now[0]);self.assertEqual(action,'WAITING_FOR_QUOTA')
        self.now[0]=wake+1
        self.assertEqual(next_action(self.s,self.config,self.now[0])[0],'ACQUIRE')

    def test_rolling_day_does_not_reset_at_calendar_midnight(self):
        self.now[0]=86390
        with self.s.db:self.s.db.executemany('INSERT INTO requests VALUES (?)',[(self.now[0],)]*900)
        self.now[0]=86410
        self.assertEqual(next_action(self.s,self.config,self.now[0])[0],'WAITING_FOR_QUOTA')
        self.now[0]=86390+86400+1
        self.assertEqual(next_action(self.s,self.config,self.now[0])[0],'ACQUIRE')

    def test_retry_after_survives_restart(self):
        self.s.put_setting('blocked_until',self.now[0]+600)
        self.s.close();self.s=State(self.path,clock=lambda:self.now[0])
        self.assertEqual(next_action(self.s,self.config,self.now[0]),('WAITING_FOR_QUOTA',1600))
        self.now[0]=1601
        self.assertEqual(next_action(self.s,self.config,self.now[0])[0],'ACQUIRE')

    def test_exhausted_shared_usage_sets_bounded_recheck(self):
        class Reply(io.BytesIO):pass
        opener=Mock(return_value=Reply(json.dumps({'current_usage':[{
            'scope':'user','remaining':0,'limit':1000,'window_seconds':86400}]}).encode()))
        client=Client(self.s,'FIXTURE',2000,opener=opener,clock=lambda:self.now[0],verify_remote=True)
        with self.assertRaises(LimitReached):client.json('https://www.courtlistener.com/api/rest/v4/recap-documents/')
        self.assertEqual(self.s.setting('quota_recheck_at'),1300)
        with self.assertRaises(LimitReached):client.json('https://www.courtlistener.com/api/rest/v4/recap-documents/')
        self.assertEqual(opener.call_count,1)

    def test_downloaded_documents_can_process_during_api_pause(self):
        self.s.put_setting('blocked_until',2000)
        with self.s.db:self.s.db.execute('INSERT INTO documents(id,docket,url,payload,status,sha) VALUES (?,?,?,?,?,?)',
            ('doc','fixture','fixture','{}','downloaded','fixturehash'))
        self.assertEqual(next_action(self.s,self.config,self.now[0])[0],'PROCESS_DOWNLOADED')

    def test_empty_queue_waits_instead_of_restart_storm(self):
        with self.s.db:self.s.db.execute("UPDATE candidates SET status='rejected'")
        self.assertEqual(next_action(self.s,self.config,self.now[0]),('WAITING_FOR_CANDIDATES',1300))

    def test_error_backoff_is_durable(self):
        self.s.put_setting('continuous_retry_at',1700)
        self.s.close();self.s=State(self.path,clock=lambda:self.now[0])
        self.assertEqual(next_action(self.s,self.config,self.now[0]),('WAITING_AFTER_ERROR',1700))

    def test_continuous_cycle_requires_explicit_config(self):
        from pipeline.unattended.worker import run
        config={'acquisition_enabled':True,'notification_ready':True,'source_retention':True}
        with self.assertRaisesRegex(ValueError,'separate enablement'):
            run(config,self.path.parent,'fixture',enabled=True,continuous_cycle_seconds=1200)

    def test_usage_check_is_reused_without_exceeding_cached_allowance(self):
        calls=[]
        class Reply(io.BytesIO):pass
        def opener(req,**kwargs):
            calls.append(req.full_url)
            body={'current_usage':[{'scope':'user','remaining':100,'limit':1000,'window_seconds':86400}]} if req.full_url.endswith('/api-usage/') else {'results':[]}
            return Reply(json.dumps(body).encode())
        client=Client(self.s,'FIXTURE',3000,opener=opener,clock=lambda:self.now[0],verify_remote=True)
        for _ in range(2):client.json('https://www.courtlistener.com/api/rest/v4/recap-documents/')
        self.assertEqual(sum(u.endswith('/api-usage/') for u in calls),1)
        self.assertEqual(self.s.setting('account_usage_cache')['allowance'],98)
        self.assertEqual(self.s.db.execute('SELECT count(*) FROM requests').fetchone()[0],3)
