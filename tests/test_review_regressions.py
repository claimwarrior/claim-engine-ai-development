"""Regressions reproduced by independent review. No live AWS or court requests."""
import copy
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

import test_integration
from pipeline.document_quality import content_doctype
from pipeline.unattended import worker
from pipeline.unattended.http import Client
from pipeline.unattended.reading import read_document
from pipeline.unattended.state import State, LimitReached
import evidence_gate
import retrieval_data


class ReviewRegressions(unittest.TestCase):
    def fixture(self):
        f=test_integration.Integration('test_success_publishes_and_duplicate_run_is_noop')
        f.setUp(); self.addCleanup(f.tearDown)
        return f

    def test_signed_opinion_can_discuss_a_complaint(self):
        text=('MEMORANDUM OPINION\nThe court finds plaintiff filed a complaint. '
              'It is hereby ordered that judgment be entered.\nUnited States District Judge')
        self.assertEqual(content_doctype(text),('COURT_DECISION',True,False))
        self.assertEqual(content_doctype('UNITED STATES DISTRICT COURT\nAMENDED COMPLAINT\nAllegations'),
                         ('PLEADING',False,False))

    def test_insufficient_evidence_has_no_factual_triggers(self):
        e={'source_document':'invoice','source_page':1,'statement':'Unverified statement',
           'mechanism':'roof_wind_hail','source_category':'ACTIVE','relationship':'CONTRADICTS',
           'relevance_explanation':'claimed','contradiction_explanation':'claimed','reviewed_by':'reviewer',
           'carrier_source_document':None,'carrier_source_page':None,'carrier_statement':'wear and tear'}
        result=evidence_gate.evaluate(False,'wear and tear',True,[e],active_claim_evidence=[e],issue_mechanism='roof_wind_hail')
        self.assertEqual(result['recommendation'],evidence_gate.INSUFF)
        self.assertEqual(result['factual_triggers'],[])

    def test_null_or_unmatched_promotion_sources_rejected(self):
        candidate={'issue_id':'test','parent_case':'case','parent_case_id':'case-1',
                   'damage_mechanism':'roof_wind_hail','disputed_building_component':'roof',
                   'issue_kind':'carrier_position','source_document':{'file':'engineer.pdf','page':1},
                   'carrier_position':{'documented':False}}
        good={'candidate':candidate,'source_documents':[candidate['source_document']]}
        retrieval_data.validate_candidate(good)
        for key in ('issue_id','source_document'):
            bad=copy.deepcopy(good); bad['candidate'][key]=None
            with self.assertRaises(ValueError): retrieval_data.validate_candidate(bad)
        for refs in (['placeholder'],[{'file':'unrelated.pdf','page':1}], [{'file':'engineer.pdf','page':True}]):
            bad=copy.deepcopy(good);bad['source_documents']=refs
            with self.assertRaises(ValueError):retrieval_data.validate_candidate(bad)

    def test_no_metadata_request_after_slow_usage_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            now=[0]; state=State(Path(tmp)/'state.sqlite',clock=lambda:now[0]); self.addCleanup(state.close)
            calls=[]
            class Reply(io.BytesIO):
                headers={}
            def opener(req,**kwargs):
                calls.append(req.full_url);now[0]=11
                return Reply(json.dumps({'current_usage':[{'scope':'user','remaining':100,'limit':100,'window_seconds':86400}]}).encode())
            client=Client(state,'FIXTURE',10,opener=opener,clock=lambda:now[0],verify_remote=True)
            with self.assertRaises(LimitReached):client.json('https://www.courtlistener.com/api/rest/v4/recap-documents/')
            self.assertEqual(len(calls),1)

    def test_repeated_sentence_does_not_duplicate_proposition_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            s=State(Path(tmp)/'state.sqlite')
            try:
                with s.db:s.db.execute('INSERT INTO documents(id,docket,url,payload,sha) VALUES (?,?,?,?,?)',('doc','1','fixture','{}','sha'))
                def execute(args,timeout):
                    return 'Pages: 1' if args[0]=='pdfinfo' else ('The estimate includes replacement cost value for roof repairs. '*2)
                row=s.db.execute('SELECT * FROM documents').fetchone()
                result=read_document(s,row,'fixture.pdf',time.time()+1000,execute=execute)
                ids=[p['proposition_id'] for p in result['propositions']]
                self.assertEqual(len(ids),1)
            finally:s.close()

    def test_deadline_backlog_is_limited_and_resumable(self):
        f=self.fixture();f.candidates.write_text('')
        s=State(f.root/'state.sqlite')
        with s.db:s.db.execute('INSERT INTO documents(id,docket,url,payload) VALUES (?,?,?,?)',('doc','123','https://storage.courtlistener.com/a.pdf','{}'))
        s.close()
        with patch.object(worker,'window',return_value=('2026-10-22',time.time()+10,time.time()+5)):
            worker.run(f.config,f.root,f.candidates,enabled=True)
        report=json.loads((f.root/'report.json').read_text())
        self.assertEqual(report['status'],'limited');self.assertEqual(report['backlog_documents'],1)
        with patch.object(worker,'read_document',side_effect=f.result) as reader:
            worker.run(f.config,f.root,f.candidates,enabled=True)
            self.assertEqual(reader.call_count,1)

    def test_complaint_only_docket_is_not_evidence_qualified(self):
        f=self.fixture()
        class ThinClient:
            def __init__(self,*args,**kwargs):pass
            def document_pages(self,*args):
                yield [{'id':100,'is_available':True,'filepath_local':'a.pdf','description':'Complaint'}],None
        with patch.object(worker,'Client',ThinClient),patch.object(worker,'download') as downloader:
            worker.run(f.config,f.root,f.candidates,enabled=True)
            downloader.assert_not_called()
        report=json.loads((f.root/'report.json').read_text())
        self.assertEqual(report['counts']['accepted'],0)
        self.assertEqual(report['candidate_statuses'],{'rejected':1})
