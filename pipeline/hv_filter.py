# -*- coding: utf-8 -*-
"""Phase 3 - configurable high-value candidate filter. Scores a docket's AVAILABLE documents against
evidence signals and assigns a RANKING tier. IMPORTANT: titles/descriptions are used for RANKING ONLY;
the FINAL evidence classification must come from reading the actual documents (read-first stage). This
component decides what to spend a resolve/download on, not what a case 'contains'.

Config is a dict of {signal: (regex, weight)}; override to retune without changing code.
"""
import re
DEFAULT_SIGNALS = {
 # signal name:                 (regex on doc description,                                       weight)
 'carrier_engineering_report':  (r'(carrier|defendant|insurer)[^.]{0,30}(engineer|forensic)|engineer|forensic|haag', 10),
 'independent_engineering_report':(r'(plaintiff|insured|independent)[^.]{0,30}(engineer|forensic)',                 10),
 # A technical inspection title is a reason to READ, not proof of authorship or findings.
 'technical_inspection_report': (r'\b(?:roof|structural|plumbing|building|property|cause and origin)\b[^|]{0,120}\b(?:inspection|consulting)\b[^|]{0,50}\breport\b|\b(?:roof|structural|plumbing|building|property) inspection report\b', 8),
 'competing_expert_opinions':   (r'rebuttal|competing|opposing expert|supplemental expert',                        9),
 'denial_or_coverage_letter':   (r'denial|declin|coverage (determination|decision|position)|reservation of rights',8),
 'carrier_or_independent_estimate':(r'estimate|xactimate|scope of (repair|work)|appraisal award|supplement',       8),
 'inspection_photographs':      (r'photo|photograph|\bfigures?\b',                                                  4),
 'testing_or_measurements':     (r'test(ing|ed)|laborat|moisture|sample|measurement',                              6),
 'coverage_dispute':            (r'coverage|exclusion|covered cause|first.?party',                                 5),
 'business_interruption':       (r'business interruption|period of restoration|lost (income|profits)|extra expense',7),
 'court_technical_finding':     (r'findings of fact|conclusions of law|memorandum (opinion|and order)|summary judgment',7),
}
TIER_RULES = {
 # tier: predicate over the set of matched signal names
 'A': lambda s: ('carrier_engineering_report' in s or 'independent_engineering_report' in s)
                and (s & {'denial_or_coverage_letter','carrier_or_independent_estimate','court_technical_finding','competing_expert_opinions'}),
 'B': lambda s: bool(s & {'carrier_engineering_report','independent_engineering_report','technical_inspection_report','denial_or_coverage_letter','carrier_or_independent_estimate','testing_or_measurements','business_interruption'}),
 'C': lambda s: bool(s & {'court_technical_finding','inspection_photographs','coverage_dispute'}),
}
class HighValueFilter:
    def __init__(self, signals=None, tier_rules=None):
        self.signals={k:(re.compile(v[0],re.I),v[1]) for k,v in (signals or DEFAULT_SIGNALS).items()}
        self.tier_rules=tier_rules or TIER_RULES
    def score_docket(self, doc_descriptions):
        """doc_descriptions: list of strings (docket-entry/document descriptions). Returns (tier, score, matched_signals)."""
        matched=set(); score=0
        joined=' || '.join(doc_descriptions or [])
        for name,(rx,w) in self.signals.items():
            if rx.search(joined): matched.add(name); score+=w
        # competing engineering if BOTH carrier and independent engineer appear, or >=2 engineer-type docs
        eng_docs=sum(1 for d in (doc_descriptions or []) if re.search(r'engineer|forensic',d,re.I))
        if eng_docs>=2: matched.add('competing_expert_opinions'); score+=9
        for tier in ('A','B','C'):
            if self.tier_rules[tier](matched): return tier, score, sorted(matched)
        return 'REJECT', score, sorted(matched)
if __name__=='__main__':
    f=HighValueFilter()
    tests=[['Carrier engineering report of roof','Independent engineering report','Xactimate estimate'],
           ['Complaint','Summons','Civil cover sheet'],
           ['Memorandum Opinion and Order','Plaintiff expert declaration']]
    for t in tests: print(f.score_docket(t),'<=',t)
