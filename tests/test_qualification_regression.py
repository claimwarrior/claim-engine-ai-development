"""Real pilot metadata false negative. These tests establish ranking, never findings."""
import unittest
from pipeline.hv_filter import HighValueFilter


class QualificationRegression(unittest.TestCase):
    def test_named_roof_inspection_report_is_a_read_candidate(self):
        tier,_,signals=HighValueFilter().score_docket([
            'Exhibit 05.10.2022 Roof Consulting Network Inspection Report'])
        self.assertEqual(tier,'B')
        self.assertIn('technical_inspection_report',signals)
        self.assertNotIn('carrier_engineering_report',signals)
        self.assertNotIn('independent_engineering_report',signals)

    def test_actual_pilot_mixed_filings_qualify_for_reading(self):
        descriptions=['Exhibit 05.10.2022 Roof Consulting Network Inspection Report',
            'Exhibit Certified Policy','Exhibit Claim File Claim Notes',
            'Partial Summary Judgment','Order on Motion in Limine']
        self.assertEqual(HighValueFilter().score_docket(descriptions)[0],'B')

    def test_pleading_only_still_rejected(self):
        self.assertEqual(HighValueFilter().score_docket(['Complaint','Civil cover sheet','Summons'])[0],'REJECT')

    def test_anonymous_report_does_not_qualify_without_technical_indicator(self):
        self.assertEqual(HighValueFilter().score_docket(['Exhibit R. Logan Report'])[0],'REJECT')
