"""Offline bulk census, bounded resume, and working-queue integration tests."""
import bz2
import csv
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from pipeline.unattended.bulk_pool import ingest,replenish,candidate
from pipeline.unattended.state import State


class BulkPool(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        self.source=self.root/'dockets.csv.bz2';self.pool=self.root/'pool.sqlite'
        text=io.StringIO();writer=csv.DictWriter(text,fieldnames=['id','pacer_case_id','court_id','case_name','nature_of_suit','cause'])
        writer.writeheader()
        for n in range(1,13):writer.writerow({'id':n,'pacer_case_id':100+n,'court_id':'txsd',
            'case_name':'Roof damage v Insurance Company' if n%2 else 'Policyholder v Insurance Company',
            'nature_of_suit':'110 Insurance','cause':'Insurance contract'})
        writer.writerow({'id':13,'pacer_case_id':'\\N','case_name':'Insurance Company','nature_of_suit':'110'})
        writer.writerow({'id':14,'pacer_case_id':114,'case_name':'Unrelated parties','nature_of_suit':'440'})
        self.source.write_bytes(bz2.compress(text.getvalue().encode()))
    def tearDown(self):self.temp.cleanup()

    def test_full_census_counts_metadata_not_cases(self):
        result=ingest(self.source,self.pool,batch_rows=2)
        self.assertEqual(result['rows'],14);self.assertEqual(result['metadata_leads'],12)
        self.assertTrue(result['complete']);self.assertEqual(result['rest_calls'],0)
        with sqlite3.connect(self.pool) as db:
            item=json.loads(db.execute('SELECT payload FROM pool_candidates LIMIT 1').fetchone()[0])
        self.assertEqual(item['likely_loss_type'],'unknown_needs_documents')
        self.assertEqual(item['qualification'],'BULK_METADATA_LEAD_NOT_EVIDENCE_VERIFIED')

    def test_resume_and_duplicate_ingestion_do_not_duplicate_ids(self):
        part=ingest(self.source,self.pool,batch_rows=2,max_rows=5)
        self.assertFalse(part['complete']);self.assertEqual(part['rows'],5)
        full=ingest(self.source,self.pool,batch_rows=3)
        self.assertTrue(full['complete']);self.assertEqual(full['metadata_leads'],12)
        self.assertEqual(ingest(self.source,self.pool)['metadata_leads'],12)

    def test_committed_progress_survives_interruption(self):
        def stop(status):raise RuntimeError('simulated interruption after commit')
        with self.assertRaises(RuntimeError):ingest(self.source,self.pool,batch_rows=3,tick=stop)
        with sqlite3.connect(self.pool) as db:self.assertEqual(db.execute('SELECT rows FROM scans').fetchone()[0],3)
        self.assertEqual(ingest(self.source,self.pool,batch_rows=2)['metadata_leads'],12)

    def test_pool_replenishes_without_reopening_prior_cases_or_resetting_quota(self):
        ingest(self.source,self.pool,batch_rows=2)
        state=State(self.root/'state.sqlite')
        try:
            state.seed([{'docket_id':'1','recap_resolvable':True}]);state.reserve_request()
            with state.db:state.db.execute("UPDATE candidates SET status='accepted' WHERE id='1'")
            self.assertEqual(replenish(state,self.pool,pending_target=3),3)
            self.assertEqual(replenish(state,self.pool,pending_target=3),0)
            self.assertEqual(state.db.execute('SELECT count(*) FROM requests').fetchone()[0],1)
            self.assertEqual(state.db.execute("SELECT status FROM candidates WHERE id='1'").fetchone()[0],'accepted')
            with state.db:state.db.execute("UPDATE candidates SET status='rejected' WHERE status='pending'")
            self.assertEqual(replenish(state,self.pool,pending_target=3),3)
            self.assertEqual(state.db.execute('SELECT count(*) FROM candidates').fetchone()[0],7)
        finally:state.close()

    def test_truncated_bzip_never_claims_a_complete_census(self):
        self.source.write_bytes(self.source.read_bytes()[:-8])
        with self.assertRaises((EOFError,OSError)):ingest(self.source,self.pool,batch_rows=2)
        with sqlite3.connect(self.pool) as db:self.assertFalse(any(r[0] for r in db.execute('SELECT complete FROM scans')))

    def test_carrier_name_does_not_assign_loss_type(self):
        result=candidate({'id':'1','pacer_case_id':'2','case_name':'State Fire Insurance Company','nature_of_suit':'110'},'fixture')
        self.assertEqual(result['likely_loss_type'],'unknown_needs_documents')
