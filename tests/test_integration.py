"""Offline worker orchestration, packaged retrieval and archival integrity checks."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from pipeline.unattended import worker
from pipeline.unattended.state import State, LimitReached
from pipeline.unattended.http import AuthenticationFailure
from pipeline.reference_integrity import validate


class Integration(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        self.candidates=self.root/'candidates.jsonl'
        self.candidates.write_text(json.dumps({'docket_id':'123','recap_resolvable':True})+'\n')
        self.config={'acquisition_enabled':True,'notification_ready':True,'source_retention':{'approved':True},
                     'bucket':'OFFLINE','courtlistener_secret_arn':'OFFLINE','verified_api_limits':[4,40,100]}
        initial=State(self.root/'state.sqlite'); initial.close()
        self.uploads=[]
        self.stack=[]
        def add(p): self.stack.append(p); p.start()
        add(patch.object(socket.socket,'connect',side_effect=AssertionError('network forbidden')))
        add(patch.object(worker,'window',return_value=('2026-10-22',time.time()+10000,time.time()+9000)))
        add(patch.object(worker,'aws_json',return_value={'SecretString':'NOT-A-REAL-TOKEN'}))
        add(patch.object(worker,'upload',side_effect=lambda p,b,k:self.uploads.append(k)))
        def fake_download(url,objects,state,deadline):
            content=b'%PDF-1.4\noffline'; sha=hashlib.sha256(content).hexdigest()
            path=Path(objects)/(sha+'.pdf'); path.parent.mkdir(exist_ok=True); path.write_bytes(content)
            return sha,path
        add(patch.object(worker,'download',side_effect=fake_download))
        class Client:
            def __init__(self,*args,**kwargs): pass
            def document_pages(self,docket,start_url=None):
                yield [{'id':100,'is_available':True,'filepath_local':'a.pdf','description':'Independent engineering report'}],None
        add(patch.object(worker,'Client',Client))
    def tearDown(self):
        for p in reversed(self.stack): p.stop()
        self.tmp.cleanup()
    def result(self,state,row,path,deadline,**kwargs):
        return {'processing_status':'FULLY_READ','num_pages':1,'pages_read':1,'failed_pages':[],
                'content_document_type':'OTHER','propositions':[]}
    def test_real_poppler_page_processing_fixture(self):
        import shutil
        if not shutil.which('pdftotext') or not shutil.which('pdfinfo'):
            self.skipTest('poppler unavailable')
        stream=b'BT /F1 12 Tf 40 100 Td (We observed visible roof hail damage during the inspection.) Tj ET'
        objects=[b'<< /Type /Catalog /Pages 2 0 R >>',b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
            b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 200] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
            b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
            b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream']
        pdf=b'%PDF-1.4\n'; offsets=[0]
        for n,obj in enumerate(objects,1):
            offsets.append(len(pdf)); pdf+=str(n).encode()+b' 0 obj\n'+obj+b'\nendobj\n'
        xref=len(pdf)
        pdf+=b'xref\n0 6\n0000000000 65535 f \n'+b''.join(('%010d 00000 n \n'%o).encode() for o in offsets[1:])
        pdf+=b'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n'+str(xref).encode()+b'\n%%EOF'
        path=self.root/'fixture.pdf'; path.write_bytes(pdf)
        state=State(self.root/'fixture.sqlite')
        try:
            with state.db:
                state.db.execute('INSERT INTO documents(id,docket,url,payload,sha) VALUES (?,?,?,?,?)',('fixture','1','x','{}',hashlib.sha256(pdf).hexdigest()))
            result=worker.read_document(state,state.db.execute('select * from documents').fetchone(),path,time.time()+1000)
            self.assertEqual(result['processing_status'],'FULLY_READ')
            self.assertTrue(result['propositions'])
            self.assertEqual(result['propositions'][0]['source_page'],1)
        finally: state.close()

    def test_success_publishes_and_duplicate_run_is_noop(self):
        with patch.object(worker,'read_document',side_effect=self.result) as reader:
            worker.run(self.config,self.root,self.candidates,enabled=True)
            worker.run(self.config,self.root,self.candidates,enabled=True)
            self.assertEqual(reader.call_count,1)
        self.assertEqual(json.loads((self.root/'report.json').read_text())['status'],'success')
        self.assertTrue((self.root/'CURRENT.json').exists())
        self.assertIn('reports/2026-10-22.json',self.uploads)
    def test_interrupt_resume_uses_download_checkpoint(self):
        with patch.object(worker,'read_document',side_effect=LimitReached('interrupt')):
            worker.run(self.config,self.root,self.candidates,enabled=True)
        self.assertEqual(json.loads((self.root/'report.json').read_text())['status'],'limited')
        with patch.object(worker,'download',side_effect=AssertionError('must reuse download')):
            with patch.object(worker,'read_document',side_effect=self.result):
                worker.run(self.config,self.root,self.candidates,enabled=True)
        self.assertEqual(json.loads((self.root/'report.json').read_text())['status'],'success')
    def test_document_error_reports_failure_without_raw_exception(self):
        with patch.object(worker,'read_document',side_effect=RuntimeError('PRIVATE TOKEN')):
            with self.assertRaisesRegex(RuntimeError,'partial'):
                worker.run(self.config,self.root,self.candidates,enabled=True)
        report=(self.root/'report.json').read_text()
        self.assertNotIn('PRIVATE',report); self.assertEqual(json.loads(report)['counts']['failed'],1)
    def test_checkpoint_failure_propagates_for_external_watchdog(self):
        with patch.object(worker,'upload',side_effect=RuntimeError('offline simulated outage')):
            with self.assertRaises(RuntimeError): worker.run(self.config,self.root,self.candidates,enabled=True)
        self.assertTrue((self.root/'checkpoint.sqlite').exists())
    def test_archived_collision_reproduced_without_rewriting_data(self):
        paths=list((ROOT/'knowledge-base/knowledge-base').rglob('SOURCE_DOCUMENT_MANIFEST.jsonl'))
        self.assertEqual(len(validate([(str(p),p) for p in paths])),112)
    def test_packaged_retrieval_loads_actual_data(self):
        package=ROOT/'knowledge-base/knowledge-base/v1.2.1/Claim-Engine-Knowledge-Base-v1.2.1/07_Knowledge_Retrieval/knowledge_retrieval_package'
        code='''import socket,sys
socket.socket.connect=lambda *a,**k: (_ for _ in ()).throw(AssertionError('network forbidden'))
sys.path.insert(0,sys.argv[1])
import hybrid_retrieval as h, retrieve_v10 as r
assert len(h.IDX.issues)>0
assert len(r.RECS)>0
assert h.search('hail',mechanism='roof_wind_hail')
print(len(h.IDX.issues),len(r.RECS))
'''
        result=subprocess.run([sys.executable,'-c',code,str(package)],capture_output=True,text=True,timeout=30)
        self.assertEqual(result.returncode,0,result.stderr)
    def test_derived_relationships_cannot_assert_verified_contradiction(self):
        intel=self.root/'intel'; intel.mkdir()
        props=[]
        for n,(kind,text) in enumerate([('CARRIER_STATEMENT','The roof had wear and tear and no covered damage.'),
                                        ('INDEPENDENT_ENGINEER_OPINION','The roof had hail storm damage and covered physical loss.')]):
            props.append({'proposition_id':str(n),'case_id':'case','document_id':str(n),'source_page':1,
                          'statement_type':kind,'factual_or_technical_statement':text,'relevant_damage_mechanism':'roof_wind_hail'})
        (intel/'evidence_propositions_v13.jsonl').write_text('\n'.join(json.dumps(p) for p in props))
        r=subprocess.run([sys.executable,str(ROOT/'pipeline/v13_issues_rels.py'),str(self.root)],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        rel=json.loads((intel/'evidence_relationships_v13.jsonl').read_text())
        self.assertEqual(rel['relationship_type'],'POTENTIAL_CONTRADICTION')
        self.assertTrue(rel['provisional']); self.assertEqual(rel['verification_status'],'PROVISIONAL_AI_DERIVED')

    def test_pagination_cursor_survives_quota_interruption(self):
        seen=[]
        class InterruptedClient:
            def __init__(self,*a,**k): pass
            def document_pages(self,docket,start_url=None):
                seen.append(start_url)
                if start_url is None:
                    yield [{'id':100,'is_available':True,'filepath_local':'a.pdf','description':'Independent engineering report'}],'https://www.courtlistener.com/api/rest/v4/recap-documents/?page=2'
                    raise LimitReached('quota')
                yield [{'id':101,'is_available':True,'filepath_local':'b.pdf','description':'Xactimate estimate'}],None
        with patch.object(worker,'Client',InterruptedClient), patch.object(worker,'read_document',side_effect=self.result):
            worker.run(self.config,self.root,self.candidates,enabled=True)
            self.assertEqual(json.loads((self.root/'report.json').read_text())['status'],'limited')
            worker.run(self.config,self.root,self.candidates,enabled=True)
        self.assertEqual(seen,[None,'https://www.courtlistener.com/api/rest/v4/recap-documents/?page=2'])
        s=State(self.root/'state.sqlite')
        try: self.assertEqual(s.db.execute('SELECT count(*) FROM documents').fetchone()[0],2)
        finally: s.close()

if __name__=='__main__': unittest.main()
