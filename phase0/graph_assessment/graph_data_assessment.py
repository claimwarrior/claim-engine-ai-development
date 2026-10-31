# -*- coding: utf-8 -*-
"""Phase 0 (item 0-5) — knowledge-graph DATA assessment. Read-only. Measures which graph edge types are
actually populatable from the shipped v1.3 knowledge base BEFORE any graph activation, and audits the
statement-type label vocabulary (item 0-1). Writes a JSON report; prints a summary. Modifies nothing."""
import os, sys, json, collections, re
REPO=sys.argv[1] if len(sys.argv)>1 else r"C:\Users\cagha\claim-engine-ai-development"
V13=os.path.join(REPO,"knowledge-base","knowledge-base","v1.3","Claim-Engine-Knowledge-Base-v1.3-Expansion")
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
props=jl(os.path.join(V13,"03_Evidence_Propositions","evidence_propositions_v13.jsonl"))
issues=jl(os.path.join(V13,"02_Issue_Intelligence","claim_issues_v13.jsonl"))
rels=jl(os.path.join(V13,"04_Evidence_Relationships","evidence_relationships_v13.jsonl"))
cases=jl(os.path.join(V13,"01_Case_Intelligence","CASE_INTELLIGENCE_RECORDS_v13.jsonl"))
report={}
# --- 0-1 label vocabulary audit ---
CANON={'CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION','CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED','POLICYHOLDER_ALLEGATION','EXPERT_OPINION','INSPECTION_OBSERVATION','ESTIMATE_FINDING','POLICY_LANGUAGE','COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME','OTHER_SUBSTANTIVE_SOURCE_FACT'}
ALIAS={'OTHER_SOURCE_FACT':'OTHER_SUBSTANTIVE_SOURCE_FACT'}  # legacy classify12 -> canonical classify13
used=collections.Counter(p['statement_type'] for p in props)
noncanon=[t for t in used if t not in CANON and t not in ALIAS]
report['label_audit']={'canonical_vocabulary_size':len(CANON),'types_in_use':dict(used),
  'noncanonical_types':noncanon,'alias_map':ALIAS,'all_canonical_or_aliased':not noncanon}
# --- 0-5 graph edge populatability ---
ncases=len(cases) or 1
def pct(n): return round(100*n/ncases,1)
# case_name present/resolvable
named=sum(1 for c in cases if (c.get('caseName') or c.get('case_name') or '').strip())
# carrier entity extractable from case name (party pattern)
CARRIER_RX=re.compile(r'\b(insurance|mutual|casualty|assurance|underwriters|lloyd|indemnity|fire (and|&) marine)\b',re.I)
carrier_entity=sum(1 for c in cases if CARRIER_RX.search((c.get('caseName') or c.get('case_name') or '')))
# flags already computed per case
has_carrier=sum(1 for c in cases if c.get('has_carrier_position'))
has_eng=sum(1 for c in cases if c.get('has_engineering_evidence'))
has_competing=sum(1 for c in cases if c.get('has_competing_technical_evidence'))
has_estimate=sum(1 for c in cases if c.get('has_estimate_evidence'))
has_court=sum(1 for c in cases if c.get('has_court_finding'))
has_outcome=sum(1 for c in cases if c.get('has_documented_outcome'))
# policy-provision mention in propositions
policy_props=sum(1 for p in props if p['statement_type']=='POLICY_LANGUAGE')
cases_with_policy=len(set(p['case_id'] for p in props if p['statement_type']=='POLICY_LANGUAGE'))
# finding->outcome linkable (case has both a court_finding and documented_outcome)
link_find_outcome=sum(1 for c in cases if c.get('has_court_finding') and c.get('has_documented_outcome'))
# competing-expert pairs actually present (two technical props opposing in a case) via relationships
TECH={'CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED','EXPERT_OPINION','INSPECTION_OBSERVATION'}
ptype={p['proposition_id']:p['statement_type'] for p in props}
competing_edges=[r for r in rels if r['relationship_type'] in ('CONTRADICTS','ALTERNATIVE_EXPLANATION') and ptype.get(r.get('source_proposition'))in TECH and ptype.get(r.get('target_proposition'))in TECH]
report['graph_edge_populatability']={
  'total_cases':len(cases),'total_propositions':len(props),'total_issues':len(issues),'total_relationships':len(rels),
  'case_name_present':{'n':named,'pct':pct(named)},
  'carrier_entity_from_name':{'n':carrier_entity,'pct':pct(carrier_entity)},
  'case_has_carrier_position':{'n':has_carrier,'pct':pct(has_carrier)},
  'case_has_engineering_evidence':{'n':has_eng,'pct':pct(has_eng)},
  'case_has_competing_technical':{'n':has_competing,'pct':pct(has_competing)},
  'case_has_estimate':{'n':has_estimate,'pct':pct(has_estimate)},
  'case_has_court_finding':{'n':has_court,'pct':pct(has_court)},
  'case_has_documented_outcome':{'n':has_outcome,'pct':pct(has_outcome)},
  'policy_provision_mentions':{'propositions':policy_props,'cases':cases_with_policy,'pct_cases':pct(cases_with_policy)},
  'finding_to_outcome_linkable_cases':{'n':link_find_outcome,'pct':pct(link_find_outcome)},
  'competing_expert_edges_present':len(competing_edges),
}
# edge-type verdict: populatable if >=20% of cases support it
def verdict(n): return 'POPULATABLE' if pct(n)>=20 else ('SPARSE' if n>0 else 'NOT_POPULATABLE')
report['edge_type_verdicts']={
  'CASE__involves__CARRIER (party)':verdict(carrier_entity),
  'CASE__disputes__CARRIER_POSITION':verdict(has_carrier),
  'CASE__cites__POLICY_PROVISION':verdict(cases_with_policy),
  'FINDING__resolves__ISSUE (court finding present)':verdict(has_court),
  'ISSUE__resulted_in__OUTCOME':verdict(link_find_outcome),
  'ENGINEER_OPINION__contradicts__ENGINEER_OPINION (competing)':('POPULATABLE' if len(competing_edges)>=5 else ('SPARSE' if competing_edges else 'NOT_POPULATABLE')),
  'CASE__related_to__CASE (dedup)':'POPULATABLE (code exists; needs case-name enrichment)',
}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'graph_data_coverage.json')
json.dump(report,open(out,'w',encoding='utf-8'),indent=2)
print('LABEL AUDIT: all canonical/aliased =',report['label_audit']['all_canonical_or_aliased'],'| noncanonical:',noncanon or 'none')
print('GRAPH DATA (',len(cases),'cases ):')
for k,v in report['edge_type_verdicts'].items(): print('  %-55s %s'%(k,v))
print('competing-expert edges actually present:',len(competing_edges))
print('wrote',out)
