import tempfile
import unittest
from pathlib import Path
from pipeline.unattended.worker import run

class SupervisedPilot(unittest.TestCase):
    def config(self):
        return dict(acquisition_enabled=True, source_retention={'approved':True}, notification_ready=True)
    def test_requires_separate_pilot_approval(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError,'pilot approval required'):
                run(self.config(),Path(d),'unused',enabled=True,supervised_pilot_seconds=600)
    def test_rejects_unbounded_or_invalid_pilot_duration(self):
        with tempfile.TemporaryDirectory() as d:
            for duration in (0,239,1801,True,600.0):
                with self.subTest(duration=duration), self.assertRaisesRegex(ValueError,'240..1800'):
                    run(dict(self.config(),supervised_pilot_approved=True),Path(d),'unused',enabled=True,supervised_pilot_seconds=duration)
    def test_approved_daytime_pilot_still_requires_initialized_state(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError,'state missing'):
                run(dict(self.config(),supervised_pilot_approved=True),Path(d),'unused',enabled=True,supervised_pilot_seconds=600)
