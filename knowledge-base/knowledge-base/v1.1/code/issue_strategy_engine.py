# -*- coding: utf-8 -*-
"""Phase 2 - apply the evidence gate to every historical issue -> issue_recommendations.jsonl.
Per-issue classification. Separates: the historical case's DOCUMENTED position, the proposed INVESTIGATION,
and any LEGAL argument requiring attorney review. A historical plaintiff allegation is never equated with a
successful challenge."""
import os, sys, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evidence_gate as EG
D=sys.argv[1]
issues=[json.loads(l) for l in open(os.path.join(D,'claim_issues.jsonl'),encoding='utf-8')]
# which cases show an expert challenge / competing opinion (-> contradicting evidence exists in the record)
intel={}
recs=os.path.join(os.path.dirname(D),'data','CLAIM_INTELLIGENCE_RECORDS.jsonl')
if os.path.exists(recs):
    for l in open(recs,encoding='utf-8'):
        r=json.loads(l); intel[r['source_case_ids'][0]]=r
out=[]
for iss in issues:
    cp=iss['carrier_position']; documented=bool(cp.get('documented')); stmt=cp.get('statement','') if documented else ''
    mech=iss['damage_mechanism']; parent=iss['parent_case_id']
    it=intel.get(parent,{})
    # contradicting evidence IN THE RECORD: only if this case shows an expert challenge/competing finding
    contra=[]
    if it.get('carrier_position_intelligence',{}).get('has_genuine_carrier_conclusion') and it.get('litigation_strategy_intelligence',{}).get('expert_challenge'):
        contra=['the record reflects a competing expert / methodology challenge (Daubert-adjacent) in this case']
    missing=iss.get('investigation_methods',[])[:6]
    res=EG.evaluate(documented, stmt, bool(mech), contradicting_evidence=contra, missing_evidence=missing)
    out.append({'issue_id':iss['issue_id'],'parent_case':iss['parent_case'],'issue_kind':iss['issue_kind'],
      'damage_mechanism':mech,'disputed_building_component':iss['disputed_building_component'],
      'recommendation':res['recommendation'],'factual_triggers':res['factual_triggers'],
      'missing_evidence':res['missing_evidence'],'rationale':res['rationale'],'gates':res['gates'],
      'historical_documented_position':(stmt[:200] if documented else 'NOT_EXTRACTED'),
      'proposed_investigation':iss.get('investigation_methods',[]),
      'legal_argument_requiring_attorney_review':('coverage/exclusion interpretation' if iss['issue_kind']=='carrier_position' and re.search(r'exclu|coverage|wholly',stmt,re.I) else 'appraisal/valuation (scope issue)' if iss['issue_kind']=='scope_valuation' else None),
      'note':'Historical documented position is evidence of a party position, NOT proof the challenge succeeded. Classification is for THIS historical issue, not an active claim.'})
with open(os.path.join(D,'issue_recommendations.jsonl'),'w',encoding='utf-8') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
dist=collections.Counter(r['recommendation'] for r in out)
print('ISSUE RECOMMENDATIONS',len(out),'| distribution:',dict(dist))
print('  CHALLENGE only where a documented carrier position is contradicted; INSUFFICIENT where position unknown.')
