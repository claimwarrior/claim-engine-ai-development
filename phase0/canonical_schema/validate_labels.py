# -*- coding: utf-8 -*-
"""Phase 0 (items 0-1, 0-3) — canonical statement-type vocabulary validator. Read-only. Checks any
propositions JSONL against the canonical vocabulary (classify13) and the legacy alias map, so label
drift can never ship silently. Exit 0 = all canonical/aliased; exit 1 = a non-canonical label found.
Backward-compatible: legacy OTHER_SOURCE_FACT is ACCEPTED via alias, never rejected."""
import sys, json, collections
CANONICAL={'CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION','CARRIER_ENGINEER_OPINION',
 'INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED','POLICYHOLDER_ALLEGATION','EXPERT_OPINION',
 'INSPECTION_OBSERVATION','ESTIMATE_FINDING','POLICY_LANGUAGE','COURT_FINDING','COURT_PROCEDURAL_RULING',
 'DOCUMENTED_OUTCOME','OTHER_SUBSTANTIVE_SOURCE_FACT'}
ALIAS={'OTHER_SOURCE_FACT':'OTHER_SUBSTANTIVE_SOURCE_FACT',   # legacy classify11/12 -> canonical classify13
       'ENGINEER_OPINION':'ENGINEER_OPINION_UNSPECIFIED'}      # legacy un-split engineer -> canonical (party unknown)
def validate(paths):
    used=collections.Counter(); bad=collections.Counter()
    for path in paths:
        for l in open(path,encoding='utf-8'):
            if not l.strip(): continue
            t=json.loads(l).get('statement_type')
            if t is None: continue
            canon=ALIAS.get(t,t); used[canon]+=1
            if canon not in CANONICAL: bad[t]+=1
    return used, bad
if __name__=='__main__':
    used,bad=validate(sys.argv[1:])
    print('canonical vocabulary size:',len(CANONICAL))
    print('labels seen (canonicalized):',dict(used.most_common()))
    if bad:
        print('NON-CANONICAL labels found:',dict(bad)); sys.exit(1)
    print('OK: every label is canonical or a known alias.'); sys.exit(0)
