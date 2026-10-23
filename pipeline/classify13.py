# -*- coding: utf-8 -*-
"""v1.3 read-first classifier (extends classify12). Adds COURT_REPORTED_CARRIER_POSITION and
OTHER_SUBSTANTIVE_SOURCE_FACT, and takes DOCUMENT CONTEXT (is the doc a court decision? a carrier
letter?) so an indirect description of the carrier is attributed correctly: the court reporting the
carrier's position vs the policyholder alleging it. All v1.2.1/v1.3 honesty guards preserved."""
import re
try:
    from classify12 import (CONTAM,DEPO,NOISE,PRAYER,OUTCOME,COND,COURT_FIND,COURT_PROC,BREACH,PLEAD_REF,
     POLICY,ESTIMATE,INDIRECT,ALLEG,DISCLAIM,ENGINEER,EXPERT,CARRIER,INSPECT,OTHERFACT,
     CARRIER_RETAIN,INDEP_RETAIN,MECH,mech_of)
except ImportError:
    from .classify12 import (CONTAM,DEPO,NOISE,PRAYER,OUTCOME,COND,COURT_FIND,COURT_PROC,BREACH,PLEAD_REF,
     POLICY,ESTIMATE,INDIRECT,ALLEG,DISCLAIM,ENGINEER,EXPERT,CARRIER,INSPECT,OTHERFACT,
     CARRIER_RETAIN,INDEP_RETAIN,MECH,mech_of)
def engineer_split(s):
    if CARRIER_RETAIN.search(s): return 'CARRIER_ENGINEER_OPINION'
    if INDEP_RETAIN.search(s): return 'INDEPENDENT_ENGINEER_OPINION'
    return 'ENGINEER_OPINION_UNSPECIFIED'
SUBSTANTIVE={'CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION','CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED','POLICYHOLDER_ALLEGATION','EXPERT_OPINION','INSPECTION_OBSERVATION','ESTIMATE_FINDING','POLICY_LANGUAGE','COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME','OTHER_SUBSTANTIVE_SOURCE_FACT'}
def classify(s, category_folder='', doc_is_court=False, doc_is_carrier=False):
    s2=s.strip()
    if len(s2)<25: return 'SKIP'
    if CONTAM.search(s2) or DEPO.search(s2): return 'SKIP'
    if NOISE.search(s2): return 'SKIP'
    if PRAYER.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if ALLEG.search(s2) or BREACH.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if OUTCOME.search(s2) and doc_is_court and not COND.search(s2): return 'DOCUMENTED_OUTCOME'
    if COURT_FIND.search(s2) and doc_is_court and not COND.search(s2): return 'COURT_FINDING'
    if COURT_PROC.search(s2) and doc_is_court: return 'COURT_PROCEDURAL_RULING'
    if BREACH.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if POLICY.search(s2) and not PLEAD_REF.search(s2): return 'POLICY_LANGUAGE'
    if ESTIMATE.search(s2): return 'ESTIMATE_FINDING'
    # indirect description of carrier: court-reported vs policyholder-alleged depends on the DOC it's in
    if INDIRECT.search(s2):
        return 'COURT_REPORTED_CARRIER_POSITION' if doc_is_court else 'POLICYHOLDER_ALLEGATION'
    if ALLEG.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if ENGINEER.search(s2) and not DISCLAIM.search(s2): return engineer_split(s2)
    if EXPERT.search(s2): return 'EXPERT_OPINION'
    if CARRIER.search(s2):
        return 'CARRIER_STATEMENT' if doc_is_carrier else 'OTHER_SUBSTANTIVE_SOURCE_FACT'
    if INSPECT.search(s2): return 'INSPECTION_OBSERVATION'
    if PLEAD_REF.search(s2) or OTHERFACT.search(s2): return 'OTHER_SUBSTANTIVE_SOURCE_FACT'
    return 'SKIP'
