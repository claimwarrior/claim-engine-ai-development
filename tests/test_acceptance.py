"""Offline acceptance tests. No sockets, AWS, CourtListener or paid APIs are permitted."""
import contextlib
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'knowledge-base/knowledge-base/v1.1/code'))
from pipeline.unattended.state import State, LimitReached, single_worker, stable_id, atomic_json
from pipeline.unattended.http import Client, download, retry_after, AuthenticationFailure, RemoteFailure
from pipeline.unattended.reading import read_document
from pipeline.unattended.worker import window, run, publish
from pipeline.document_quality import content_doctype, completeness
from pipeline.reference_integrity import validate, resolve
from pipeline.classify13 import classify
import evidence_gate as EG
import claim_issue_analyzer as CIA
import copilot_api
import hybrid_retrieval as HR
import knowledge_versioning as KV
import knowledge_promotion as KP
import knowledge_ingestion as KI
spec=importlib.util.spec_from_file_location('controller',ROOT/'deployment/controller.py')
controller=importlib.util.module_from_spec(spec); spec.loader.exec_module(controller)
spec=importlib.util.spec_from_file_location('build_template',ROOT/'deployment/build_template.py')
builder=importlib.util.module_from_spec(spec); spec.loader.exec_module(builder)


class Reply(io.BytesIO):
    def __init__(self,data,headers=None):
        super().__init__(data); self.headers=headers or {}


class Offline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.network=patch.object(socket.socket,'connect',side_effect=AssertionError('network forbidden in offline tests'))
        cls.network.start()
    @classmethod
    def tearDownClass(cls): cls.network.stop()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        self.now=[100000.0]; self.s=State(self.root/'state.sqlite',clock=lambda:self.now[0])
    def tearDown(self): self.s.close(); self.tmp.cleanup()
    def sleep(self,n): self.now[0]+=n
    def client(self,opener,deadline=200000):
        return Client(self.s,'TEST-NOT-A-REAL-TOKEN',deadline,opener=opener,clock=lambda:self.now[0],sleep=self.sleep)

    def test_actual_shared_account_usage_checked_before_request(self):
        replies=iter([{'current_usage':[{'scope':'user','limit':125,'remaining':0,'window_seconds':86400}]},{}])
        c=self.client(lambda *a,**k:Reply(json.dumps(next(replies)).encode())); c.verify_remote=True
        with self.assertRaisesRegex(LimitReached,'shared account'):
            c.json('https://www.courtlistener.com/api/rest/v4/x/')
        self.assertEqual(self.s.db.execute('select count(*) from requests').fetchone()[0],1)

    def test_rolling_quota_survives_restart_and_failed_reservations(self):
        for _ in range(4): self.s.reserve_request()
        with self.assertRaises(LimitReached): self.s.reserve_request()
        other=State(self.root/'state.sqlite',clock=lambda:self.now[0])
        try:
            with self.assertRaises(LimitReached): other.reserve_request()
        finally: other.close()
        self.now[0]+=61; self.s.reserve_request()
        self.assertEqual(self.s.db.execute('select count(*) from requests').fetchone()[0],5)

    def test_daily_limit_does_not_reset_at_midnight(self):
        for _ in range(2): self.s.reserve_request((100,100,2))
        self.now[0]+=3601
        with self.assertRaises(LimitReached): self.s.reserve_request((100,100,2))

    def test_retry_count_and_full_retry_after(self):
        calls=[]
        def opener(req,timeout):
            calls.append(req)
            if len(calls)==1: raise urllib.error.HTTPError(req.full_url,429,'x',{'Retry-After':'120'},None)
            return Reply(b'{"ok":true}')
        self.assertTrue(self.client(opener).json('https://www.courtlistener.com/api/rest/v4/x/')['ok'])
        self.assertEqual(self.now[0],100120)
        self.assertEqual(self.s.db.execute('select count(*) from requests').fetchone()[0],2)

    def test_retry_delay_persists_and_deadline_is_respected(self):
        def fail(req,timeout): raise urllib.error.HTTPError(req.full_url,429,'x',{'Retry-After':'900'},None)
        with self.assertRaises(LimitReached): self.client(fail,100100).json('https://www.courtlistener.com/api/rest/v4/x/')
        self.assertEqual(self.s.setting('blocked_until'),100900)

    def test_exhausted_retries_raise_and_all_attempts_count(self):
        def fail(req,timeout): raise urllib.error.HTTPError(req.full_url,503,'x',{},None)
        c=self.client(fail); c.limits=(100,100,100)
        with self.assertRaises(RemoteFailure): c.json('https://www.courtlistener.com/api/rest/v4/x/')
        self.assertEqual(self.s.db.execute('select count(*) from requests').fetchone()[0],6)

    def test_auth_failure_is_redacted(self):
        def fail(req,timeout): raise urllib.error.HTTPError(req.full_url,401,'PRIVATE-TEXT',{},None)
        with self.assertRaisesRegex(AuthenticationFailure,'authentication rejected') as e:
            self.client(fail).json('https://www.courtlistener.com/api/rest/v4/x/')
        self.assertNotIn('PRIVATE',str(e.exception))

    def test_pagination_and_unapproved_next_url(self):
        replies=iter([{'results':[{'id':1}],'next':'?page=2'}, {'results':[{'id':2}],'next':None}])
        c=self.client(lambda *a,**k:Reply(json.dumps(next(replies)).encode()))
        self.assertEqual([d['id'] for d in c.documents('x')],[1,2])
        c=self.client(lambda *a,**k:Reply(b'{"results":[],"next":"https://evil.test/"}'))
        with self.assertRaises(RemoteFailure): list(c.documents('x'))

    def test_quota_wait_is_not_a_busy_retry(self):
        for _ in range(4): self.s.reserve_request()
        c=self.client(lambda *a,**k:Reply(b'{}'))
        c.json('https://www.courtlistener.com/api/rest/v4/x/')
        self.assertGreater(self.now[0],100060)

    def test_atomic_pdf_dedup_keeps_both_references(self):
        data=b'%PDF-1.4\nfixture'
        opener=lambda *a,**k:Reply(data,{'Content-Length':str(len(data))})
        a,p=download('https://storage.courtlistener.com/a.pdf',self.root/'objects',self.s,200000,opener=opener,clock=lambda:self.now[0])
        b,q=download('https://storage.courtlistener.com/b.pdf',self.root/'objects',self.s,200000,opener=opener,clock=lambda:self.now[0])
        self.assertEqual(a,b); self.assertTrue(p.exists()); self.assertEqual(p,q)
        self.assertFalse((p.parent/'download.part').exists())

    def test_size_truncation_and_nonpdf_are_rejected_without_final_objects(self):
        for data,headers,maximum in [(b'HTML',{},10),(b'%PDF-abc',{'Content-Length':'30'},100),(b'%PDF-'+b'x'*50,{},20)]:
            with self.subTest(data=data):
                with self.assertRaises((RemoteFailure,LimitReached)):
                    download('https://storage.courtlistener.com/a.pdf',self.root/'objects',self.s,200000,
                             maximum=maximum,opener=lambda *a,**k:Reply(data,headers),clock=lambda:self.now[0])
                self.assertEqual(list((self.root/'objects').glob('*.pdf')),[])

    def test_legacy_downloader_materializes_duplicate_destinations(self):
        from pipeline.downloader import Downloader
        pdf=b'%PDF-1.4\n'+b'x'*600
        dl=Downloader(workers=2,retries=1,manifest_path=str(self.root/'downloads.jsonl'))
        with patch('urllib.request.urlopen',side_effect=lambda *a,**k:Reply(pdf,{'Content-Length':str(len(pdf))})):
            result=dl.fetch_many([('https://storage.courtlistener.com/a',str(self.root/'a.pdf')),
                                  ('https://storage.courtlistener.com/b',str(self.root/'b.pdf'))])
        self.assertEqual(result['failures'],0)
        self.assertEqual((self.root/'a.pdf').read_bytes(),(self.root/'b.pdf').read_bytes())
        self.assertEqual(len(dl.done),2)

    def test_byte_reservation_and_single_worker_lock(self):
        self.s.reserve_download(20,30)
        with self.assertRaises(LimitReached): self.s.reserve_download(20,30)
        with single_worker(self.root/'lock'):
            with self.assertRaises(BlockingIOError):
                with single_worker(self.root/'lock'): pass

    def test_durable_backup_and_idempotent_seed(self):
        self.s.seed([{'docket_id':1,'recap_resolvable':True}]*2)
        self.s.backup(self.root/'backup.sqlite')
        with sqlite3.connect(self.root/'backup.sqlite') as db:
            self.assertEqual(db.execute('select count(*) from candidates').fetchone()[0],1)
        atomic_json(self.root/'x.json',{'ok':True}); self.assertTrue(json.loads((self.root/'x.json').read_text())['ok'])

    def test_page_recovery_no_60_percent_fully_read(self):
        pages={n:{'status':'READ' if n<=6 else 'OCR_FAILED'} for n in range(1,11)}
        self.assertEqual(completeness(10,pages),'PARTIALLY_READ')
        self.assertEqual(completeness(6,pages),'FULLY_READ')

    def test_page_ocr_resume_and_real_page_numbers(self):
        did='test-doc'; self.s.db.execute('INSERT INTO documents(id,docket,url,payload) VALUES (?,?,?,?)',(did,'1','x','{}')); self.s.db.commit()
        calls=[]
        def execute(args,timeout):
            calls.append(args)
            if args[0]=='pdfinfo': return 'Pages: 3\n'
            if args[0]=='pdftotext':
                return '' if args[2]=='2' else 'We observed visible roof damage during the site inspection.'
            if args[0]=='tesseract': return 'We observed hail mat fractures on the roof shingles.'
            return ''
        row=self.s.db.execute('select * from documents').fetchone()
        out=read_document(self.s,row,'fake.pdf',200000,execute=execute,clock=lambda:self.now[0])
        self.assertEqual(out['processing_status'],'FULLY_READ')
        self.assertIn(2,[p['source_page'] for p in out['propositions']])
        calls.clear(); again=read_document(self.s,row,'fake.pdf',200000,execute=execute,clock=lambda:self.now[0])
        self.assertEqual(len(calls),1); self.assertEqual(out,again)

    def test_ocr_failure_stays_partial(self):
        self.s.db.execute('INSERT INTO documents(id,docket,url,payload) VALUES (?,?,?,?)',('doc','1','x','{}')); self.s.db.commit()
        def execute(args,timeout):
            if args[0]=='pdfinfo': return 'Pages: 1'
            return ''
        out=read_document(self.s,self.s.db.execute('select * from documents').fetchone(),'x',200000,
                          execute=execute,clock=lambda:self.now[0])
        self.assertEqual(out['processing_status'],'OCR_FAILED'); self.assertEqual(out['failed_pages'],[1])

    def test_complaint_caption_is_not_judicial_authorship(self):
        text='UNITED STATES DISTRICT COURT\nCOMPLAINT\nPlaintiff alleges the insurer denied the claim.'
        self.assertEqual(content_doctype(text),('PLEADING',False,False))
        self.assertFalse(content_doctype('UNITED STATES DISTRICT COURT')[1])
        self.assertEqual(content_doctype('OPINION AND ORDER\nIt is hereby ordered.\nUnited States District Judge')[0],'COURT_DECISION')

    def test_no_carrier_attribution_from_adverse_keywords(self):
        s='Roof deterioration and wear and tear were discussed by the property owner.'
        self.assertNotEqual(classify(s), 'CARRIER_STATEMENT')
        self.assertEqual(classify('Plaintiff alleges the court found that the hail claim was covered.',doc_is_court=True),'POLICYHOLDER_ALLEGATION')
        self.assertNotEqual(classify('The court found that the insurer wrongly denied the roof claim.'),'COURT_FINDING')

    def evidence(self):
        cp={'source_document':'denial','source_page':1,'statement':'Hail damage excluded as wear and tear',
            'mechanism':'roof_wind_hail','source_category':'ACTIVE'}
        ev={'source_document':'engineer','source_page':4,'statement':'Fresh hail fractures observed',
            'mechanism':'roof_wind_hail','source_category':'ACTIVE','relationship':'CONTRADICTS',
            'relevance_explanation':'same slope and event','contradiction_explanation':'fresh fractures conflict with exclusively age-related damage',
            'reviewed_by':'named analyst','carrier_source_document':'denial','carrier_source_page':1,'carrier_statement':cp['statement']}
        review={'completed':True,'reviewed_by':'analyst','mechanism':'roof_wind_hail','missing':[],'conflicting':[]}
        rationale={'source_document':'engineer','source_page':4,'statement':'Cited fresh fractures contradict the exclusively age-related explanation.', 'mechanism':'roof_wind_hail'}
        return cp,ev,review,rationale

    def test_unrelated_plumbing_invoice_never_passes_hail_gate(self):
        out=EG.evaluate(True,'wear and tear',True,contradicting_evidence=['plumbing invoice'],active_claim_evidence=['plumbing invoice'])
        self.assertEqual(out['recommendation'],EG.INSUFF); self.assertFalse(all(out['gates'].values()))
        cp,ev,review,rationale=self.evidence(); ev['mechanism']='water_plumbing'
        out=EG.evaluate(True,cp['statement'],True,[ev],active_claim_evidence=[ev],issue_mechanism='roof_wind_hail',carrier_source=cp,conflict_review=review,source_rationale=rationale)
        self.assertEqual(out['recommendation'],EG.INSUFF)

    def test_each_evidence_gate_independently_required(self):
        cp,ev,review,rationale=self.evidence()
        kwargs=dict(contradicting_evidence=[ev],active_claim_evidence=[ev],issue_mechanism='roof_wind_hail',carrier_source=cp,conflict_review=review,source_rationale=rationale)
        self.assertEqual(EG.evaluate(True,cp['statement'],True,**kwargs)['recommendation'],EG.CHALLENGE)
        for field in ('carrier_source','issue_mechanism','contradicting_evidence','conflict_review','source_rationale'):
            with self.subTest(field=field):
                altered=dict(kwargs); altered[field]=None
                self.assertEqual(EG.evaluate(True,cp['statement'],True,**altered)['recommendation'],EG.INSUFF)
        ev.pop('contradiction_explanation')
        self.assertEqual(EG.evaluate(True,cp['statement'],True,**kwargs)['recommendation'],EG.INSUFF)

    def test_nonempty_carrier_string_and_absence_of_contradiction_not_support(self):
        issues=CIA.identify_issues({'loss_type':'roof_wind_hail','carrier_position':'wear and tear'})
        self.assertFalse(issues[0]['carrier_position_documented'])
        self.assertEqual(EG.evaluate(True,'wear and tear',True)['recommendation'],EG.INSUFF)

    def test_carrier_source_for_other_issue_is_not_documented(self):
        cp,_,_,_=self.evidence()
        cp['mechanism']='water_plumbing'
        issues=CIA.identify_issues({'loss_type':'roof_wind_hail','carrier_position':cp['statement'],'carrier_source':cp})
        self.assertFalse(next(i for i in issues if i['damage_mechanism']=='roof_wind_hail')['carrier_position_documented'])

    def test_claim_output_does_not_call_plumbing_invoice_hail_contradiction(self):
        cp,_,_,_=self.evidence()
        claim={'loss_type':'roof_wind_hail','carrier_position':cp['statement'],'carrier_source':cp,
               'available_evidence':['unrelated plumbing invoice']}
        out=copilot_api.analyze_claim_op({'active_claim':claim})['result']
        self.assertTrue(all(g['recommendation']==EG.INSUFF for g in out['7_strategy_assessment']))
        assessment=json.dumps(out['4_evidence_assessment'])
        self.assertNotIn('unrelated plumbing invoice',assessment)
        self.assertIn('[ACTIVE]_supplied_facts',out['1_claim_overview'])

    def test_issue_operation_scopes_strategy(self):
        claim={'loss_type':'roof hail and water leak','carrier_position':'hail and water excluded'}
        out=copilot_api.analyze_issue_op({'active_claim':claim,'issue_mechanism':'water_plumbing'})
        self.assertEqual(len(out['strategy']),1)
        self.assertTrue(all(i['damage_mechanism']=='water_plumbing' for i in out['issues']))
        out=copilot_api.analyze_issue_op({'active_claim':claim,'issue_mechanism':'does_not_exist'})
        self.assertEqual(out['strategy'],[])

    def test_cross_version_id_ambiguity_requires_qualified_reference(self):
        rows=[{'document_id':'CE-DOC-1','version':'1.2.1','sha256':'a'}, {'document_id':'CE-DOC-1','version':'1.3','sha256':'b'}]
        with self.assertRaises(ValueError): resolve(rows,'CE-DOC-1')
        self.assertEqual(resolve(rows,'CE-DOC-1',version='1.3',sha256='b')['sha256'],'b')
        self.assertNotEqual(stable_id('CE-DOC-v2','courtlistener','1'),'CE-DOC-1')
        for i,r in enumerate(rows): (self.root/str(i)).write_text(json.dumps(r)+'\n')
        self.assertEqual(len(validate([('a',self.root/'0'),('b',self.root/'1')])),1)

    def test_promotion_loaded_on_next_search_and_rejection_removes_it(self):
        candidate=dict(HR.IDX.issues[0]); candidate.update(issue_id='OFFLINE-PROMOTED',damage_mechanism='test_mechanism')
        payload={'candidate':candidate,'source_documents':[{'document_id':'test-source','page':1}]}
        KV.append_version(self.root,'candidate','PENDING_REVIEW',payload)
        KP.promote(self.root,'candidate','offline reviewer')
        with patch.object(HR,'DATA',str(self.root)):
            self.assertEqual(HR.search('test',mechanism='test_mechanism')[0]['issue_id'],'OFFLINE-PROMOTED')
            KP.reject(self.root,'candidate','reviewer','wrong')
            self.assertEqual(HR.search('test',mechanism='test_mechanism'),[])
        KV.append_version(self.root,'bad','PENDING_REVIEW',{'candidate':{'note':'free form'},'source_documents':['x']})
        with self.assertRaises(ValueError): KP.promote(self.root,'bad','reviewer')

    def test_checkpoint_restore_checks_hash_and_refuses_overwrite(self):
        import importlib.util
        spec=importlib.util.spec_from_file_location('checkpoint_tool',ROOT/'deployment/checkpoint_tool.py')
        tool=importlib.util.module_from_spec(spec); spec.loader.exec_module(tool)
        source=self.root/'backup.sqlite'; self.s.backup(source)
        manifest=self.root/'manifest.json'
        manifest.write_text(json.dumps({'schema_version':2,'sha256':hashlib.sha256(source.read_bytes()).hexdigest()}))
        destination=self.root/'restored.sqlite'
        tool.restore(source,manifest,destination)
        with self.assertRaises(ValueError): tool.restore(source,manifest,destination)
        manifest.write_text(json.dumps({'schema_version':2,'sha256':'bad'}))
        with self.assertRaisesRegex(ValueError,'mismatch'): tool.restore(source,manifest,self.root/'bad.sqlite')

    def test_worker_disabled_before_any_aws_or_http_call(self):
        with patch('pipeline.unattended.worker.aws_json',side_effect=AssertionError('AWS called')):
            with self.assertRaisesRegex(ValueError,'disabled'): run({},self.root,'missing')
            with self.assertRaisesRegex(ValueError,'pending'): run({'acquisition_enabled':True},self.root,'missing',enabled=True)

    def test_window_dst_and_disabled_template(self):
        for date in ['2026-10-23T05:00:00+00:00','2026-11-01T06:00:00+00:00']:
            _,stop,admit=window(datetime.fromisoformat(date))
            self.assertLess(admit,stop)
        with self.assertRaises(LimitReached): window(datetime(2026,10,23,19,tzinfo=timezone.utc))
        t=builder.template()
        schedules=[r for r in t['Resources'].values() if r['Type']=='AWS::Scheduler::Schedule']
        self.assertEqual(len(schedules),4)
        self.assertTrue(all(s['Properties']['State']=='DISABLED' for s in schedules))
        self.assertEqual(t['Resources']['Controller']['Properties']['Environment']['Variables']['READY'],'false')
        self.assertFalse(json.loads((ROOT/'deployment/worker-config.json').read_text())['acquisition_enabled'])
        self.assertEqual(json.loads((ROOT/'deployment/worker-stack.json').read_text()),t)


class CloudError(Exception):
    def __init__(self,code): self.response={'Error':{'Code':code}}

class S3:
    def __init__(self): self.objects={}
    def get_object(self,Bucket,Key):
        if Key not in self.objects: raise CloudError('NoSuchKey')
        return {'Body':io.BytesIO(self.objects[Key])}
    def put_object(self,Bucket,Key,Body,IfNoneMatch=None):
        if IfNoneMatch=='*' and Key in self.objects: raise CloudError('PreconditionFailed')
        self.objects[Key]=Body
    def list_objects_v2(self,Bucket,Prefix,**kwargs):
        return {'Contents':[{'Key':k} for k in self.objects if k.startswith(Prefix)]}
class EC2:
    def __init__(self): self.state='stopped'; self.starts=0; self.stops=0
    def describe_instances(self,**kwargs): return {'Reservations':[{'Instances':[{'State':{'Name':self.state}}]}]}
    def start_instances(self,**kwargs): self.starts+=1; self.state='running'
    def stop_instances(self,**kwargs): self.stops+=1; self.state='stopped'
class SNS:
    def __init__(self): self.messages=[]
    def publish(self,**kwargs): self.messages.append(kwargs)

class Control(unittest.TestCase):
    def setUp(self): self.s=S3(); self.ec=EC2(); self.sns=SNS()
    def call(self,action,now='2026-10-23T05:00:00+00:00',**kwargs):
        return controller.handle({'action':action},s3=self.s,ec2=self.ec,sns=self.sns,bucket='b',instance='i',topic='t',now=datetime.fromisoformat(now),**kwargs)
    def test_disabled_start_and_duplicate_delivery(self):
        self.assertEqual(self.call('start')['status'],'not_admitted')
        self.call('start',ready=True); self.ec.state='stopped'
        self.call('start',ready=True)
        self.assertEqual(self.ec.starts,1)
    def test_monthly_admission_limit(self):
        for n in range(31): self.s.objects['control/admissions/2026-10/'+str(n)+'.json']=b'{}'
        self.assertEqual(self.call('start',ready=True)['status'],'budget_refused'); self.assertEqual(self.ec.starts,0)
    def test_failed_worker_stops_and_reports_without_laptop(self):
        self.ec.state='running'
        self.assertEqual(self.call('watchdog',now='2026-10-23T09:00:00+00:00')['status'],'watchdog_stop')
        self.assertEqual(self.ec.stops,1); self.assertTrue(self.sns.messages)
        report=self.call('morning',now='2026-10-23T14:00:00+00:00')
        self.assertEqual(report['status'],'MISSED_RUN')
    def test_missed_run_alert_is_deduplicated(self):
        self.call('watchdog',now='2026-10-23T09:00:00+00:00'); self.call('watchdog',now='2026-10-23T09:05:00+00:00')
        self.assertEqual(len(self.sns.messages),1)
    def test_cutoff_does_not_depend_on_worker(self):
        self.call('cutoff'); self.assertEqual(self.ec.stops,1)

if __name__=='__main__': unittest.main()
