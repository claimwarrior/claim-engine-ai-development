import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from pipeline.unattended.bulk_download import fetch
from pipeline.unattended.state import atomic_json

URL='https://com-courtlistener-storage.s3.amazonaws.com/bulk-data/dockets-2026-09-30.csv.bz2'
class Reply(io.BytesIO):
    def __init__(self,body,status=200,headers=None):super().__init__(body);self.status=status;self.headers=headers or {}

class BulkDownload(unittest.TestCase):
    def setUp(self):self.temp=tempfile.TemporaryDirectory();self.target=Path(self.temp.name)/'snapshot.bz2'
    def tearDown(self):self.temp.cleanup()
    def test_bounded_download_and_verified_reuse(self):
        data=b'fixture snapshot'
        def opener(req,**kwargs):return Reply(b'' if req.get_method()=='HEAD' else data,headers={'Content-Length':str(len(data)),'ETag':'"version"'})
        first=fetch(URL,self.target,opener=opener,reserve=0)
        self.assertEqual(first['rest_calls'],0);self.assertEqual(self.target.read_bytes(),data)
        self.assertEqual(fetch(URL,self.target,opener=opener,reserve=0),first)

    def test_resume_uses_range_and_preserves_bytes(self):
        data=b'0123456789';Path(str(self.target)+'.part').write_bytes(data[:4])
        atomic_json(str(self.target)+'.download.json',{'url':URL,'bytes':10,'etag':'"v"'})
        def opener(req,**kwargs):
            if req.get_method()=='HEAD':return Reply(b'',headers={'Content-Length':'10','ETag':'"v"'})
            self.assertEqual(req.get_header('Range'),'bytes=4-')
            return Reply(data[4:],206,{'Content-Range':'bytes 4-9/10'})
        fetch(URL,self.target,opener=opener,reserve=0);self.assertEqual(self.target.read_bytes(),data)

    def test_ignored_range_does_not_append_duplicate_full_file(self):
        Path(str(self.target)+'.part').write_bytes(b'0123')
        atomic_json(str(self.target)+'.download.json',{'url':URL,'bytes':10,'etag':'"v"'})
        def opener(req,**kwargs):return Reply(b'',headers={'Content-Length':'10','ETag':'"v"'}) if req.get_method()=='HEAD' else Reply(b'0123456789')
        with self.assertRaisesRegex(ValueError,'resume range'):fetch(URL,self.target,opener=opener,reserve=0)
        self.assertEqual(Path(str(self.target)+'.part').read_bytes(),b'0123')

    def test_changed_snapshot_refuses_resume(self):
        atomic_json(str(self.target)+'.download.json',{'url':URL,'bytes':10,'etag':'"old"'})
        opener=lambda *a,**k:Reply(b'',headers={'Content-Length':'10','ETag':'"new"'})
        with self.assertRaisesRegex(ValueError,'snapshot changed'):fetch(URL,self.target,opener=opener,reserve=0)

    def test_unapproved_destination_rejected_before_network(self):
        with self.assertRaises(ValueError):fetch('https://example.invalid/snapshot',self.target,opener=lambda *a,**k:self.fail('network attempted'))
