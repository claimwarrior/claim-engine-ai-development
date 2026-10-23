# -*- coding: utf-8 -*-
"""Shared strict statement-attribution classifier (v3). Returns one of:
 CARRIER_ENGINEER_CONCLUSION, POLICY_WORDING, PLAINTIFF_ALLEGATION, PLAINTIFF_ALLEGATION_INDIRECT,
 DEPOSITION_QA, OWNER_OBSERVATION, COURT_FINDING, UNRELATED_CONTAMINANT, UNCLASSIFIED.
Order matters: policy definitions / payment provisions and deposition Q&A are caught BEFORE the carrier
test, so provisions that merely contain 'caused by' are not promoted to carrier conclusions.
A CARRIER conclusion requires a genuine report/opinion marker AND must survive all earlier exclusions."""
import re
CONTAM=re.compile(r'national park|cultural (landscape|resources)|natural resources|reflecting pool|\bspecies\b|\bhabitat\b|clean water act|code of federal regulations|rulemaking|virtual currenc',re.I)
# DEPOSITION transcript: genuine markers only (Q&A, 'deposition', examination-by, page/line cite, reporter)
DEPO=re.compile(r'(^|\s)[QA]\.\s|\bdeposition (of|transcript|testimony)|examination by (mr|ms|mrs|counsel|the)|page \d+,? line \d+|certified (court )?reporter|sworn (and )?(deposed|testi)|\bdirect examination\b|\bcross-examination\b|witness (testified|stated)',re.I)
# POLICY WORDING / definitions / provisions (aggressive, before carrier test)
POLICY=re.compile(r'\b[A-Z][A-Za-z ]{2,30}\bmeans (direct )?(physical )?loss or (physical )?damage|means direct (physical )?loss|this (extension|exclusion|additional coverage|provision|endorsement|limitation|coverage|insurance) (applies|does not apply|is amended|means)|the most we will pay|limit of insurance|we will pay (the amount|up to|for|no more)|up to \$[\d,]+|\bwe will not pay\b|this peril does not include|covered cause of loss\b|volcanic action means|volcanic action,? we will|biological deterioration means|actual cash value means|replacement cost (basis|value means)|you will be required to pay|annual premium|declarations page|\bdeductible\b|subject to the (terms|following)|perils insured against|we cover|we do not cover|loss settlement|\blessee\b|surrender(ing)? .{0,10}premises|the following (is added|exclusion)|property not covered',re.I)
# INDIRECT: plaintiff/complaint DESCRIBING or CHALLENGING the carrier (not the carrier's own words)
INDIRECT=re.compile(r'\b(defendant|insurer|carrier|the company)\b[^.]{0,40}(issued|relied|asserted|claimed|stated|denied|determined|concluded|alleged|took the position)[^.]{0,30}(that|letter|report|asserting|a (coverage )?denial)|plaintiff (disputes|contends|alleges|further|maintains|asserts)|according to (the )?(defendant|insurer|carrier)|the (report|letter) (states|asserts|claims) that',re.I)
# DIRECT plaintiff allegation / averment
ALLEG=re.compile(r'\bplaintiff[s]?\b[^.]{0,50}(made themselves|fully cooperated|seek|suffer|is entitled|repeats and realleges|demand)|fully cooperated|upon information and belief|at all times[^.]{0,25}(plaintiff|material)|\bdefendant (failed|breached|refused|is liable|knew or should)\b',re.I)
# OWNER/RESIDENT observation (lay statement, often quoted)
OWNER=re.compile(r'(we found|we noticed|we observed|standing on our|our balcony|our apartment|our building|residents?.{0,20}(complain|notic)|tenant.{0,15}(report|complain))',re.I)
COURT=re.compile(r'\bthe court\b[^.]{0,40}(find|conclud|hold|grant|den|is persuaded)|it is (hereby )?ordered|\bwe (hold|conclude|affirm|reverse)\b|report and recommendation|magistrate judge (recommend|find)|findings? of fact',re.I)
# CARRIER/ENGINEER conclusion: genuine report/opinion markers (must survive all above)
CARRIER=re.compile(r'it is (our|my) (professional |technical )?opinion|(our|the) (inspection|investigation|examination|findings?|report|review|analysis|evaluation)[^.]{0,45}(reveal|determin|conclud|found|indicat|show|note|did not (reveal|find)|identif)|\b(we|[A-Z][a-z]+ (Engineering|Forensics|Consulting|Group))[^.]{0,22}(determined|concluded|observed|opine|noted that|found (no|that|evidence))|to a reasonable degree of (engineering|scientific) (certainty|probability)|no (functional|storm|wind|hail|covered) damage (was )?(observed|found|present|noted|identif)|the (damage|loss) (is|was|appears to be) (consistent with|attributable to|the result of|typical of|caused by [a-z]+ (wear|deterioration|age))|is cosmetic in nature|based on (our|my) (inspection|site visit|examination|findings)',re.I)
def classify(s):
    s2=s.strip()
    if CONTAM.search(s2): return 'UNRELATED_CONTAMINANT'
    if DEPO.search(s2): return 'DEPOSITION_QA'
    if POLICY.search(s2): return 'POLICY_WORDING'
    if INDIRECT.search(s2): return 'PLAINTIFF_ALLEGATION_INDIRECT'
    if ALLEG.search(s2): return 'PLAINTIFF_ALLEGATION'
    if OWNER.search(s2): return 'OWNER_OBSERVATION'
    if COURT.search(s2): return 'COURT_FINDING'
    if CARRIER.search(s2): return 'CARRIER_ENGINEER_CONCLUSION'
    return 'UNCLASSIFIED'
GENUINE='CARRIER_ENGINEER_CONCLUSION'
