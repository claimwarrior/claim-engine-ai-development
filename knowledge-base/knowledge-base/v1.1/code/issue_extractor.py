# -*- coding: utf-8 -*-
"""Phase 1 - issue-level extraction. One historical case may contain multiple distinct issues.
Issues are created ONLY where the SOURCE establishes a meaningful issue:
  (a) each GENUINE attributed carrier/engineer conclusion -> a 'carrier_position' issue, with the damage
      mechanism derived from the CONCLUSION PASSAGE (not the case label) - so a plumbing conclusion inside a
      roof-labeled case yields a water issue, never a roof issue;
  (b) a documented estimate/scope dispute (scope line-items present in the filed estimate) -> a
      'scope_valuation' issue (carrier position may be NOT_EXTRACTED).
Keyword-only denial grounds do NOT create issues. Cases with neither signal are preserved as retrievable
references with no invented dispute.
Outputs: claim_issues.jsonl, issue_evidence_links.jsonl, issue_relationships.jsonl."""
import os, sys, re, json, collections
AUTO=sys.argv[1]; OUT=sys.argv[2]
def loadjl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
intel={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_intelligence_records.jsonl'))}
reason={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_reasoning_records_auto.jsonl'))}
outs={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_outcomes.jsonl'))}
MECH=[('roof_wind_hail',r'\broof\b|shingle|\bhail\b|\bwind\b|storm|uplift|membrane|tpo|flashing'),
 ('fire_smoke',r'\bfire\b|smoke|soot|char|burn|flame|combust'),
 ('water_plumbing',r'water|plumb|pipe|leak|moistur|saturat|sewer|drain|freez|discharge|seepage|supply line'),
 ('structural_foundation',r'foundation|settl|structural|movement|\bcrack|soil|footing|slab|heave|differential')]
COMPONENT=[('roof covering',r'roof|shingle|membrane|tpo|tile'),('flashing',r'flashing'),('gutter/downspout',r'gutter|downspout'),
 ('wall/siding',r'wall|siding|stucco|brick|masonry'),('drywall/interior',r'drywall|ceiling|paint|interior'),
 ('plumbing/supply',r'pipe|plumb|supply line|valve|fitting|solder'),('foundation/slab',r'foundation|slab|footing'),
 ('framing',r'framing|joist|beam|truss|stud'),('HVAC',r'hvac|duct|condenser'),('electrical',r'electrical|wiring')]
DOCUMENTED={'PLAINTIFF_JUDGMENT','DEFENDANT_JUDGMENT','SETTLED_OR_DISMISSED_W_PREJUDICE','SETTLED_CONSENT_JUDGMENT','DEFENDANT_SJ'}
def mech_of(text, fallback):
    best=(fallback,0)
    for m,pat in MECH:
        n=len(re.findall(pat,text,re.I))
        if n>best[1]: best=(m,n)
    return best[0]
def component_of(text):
    for c,pat in COMPONENT:
        if re.search(pat,text,re.I): return c
    return 'unspecified'
def oc(o): return (o.get('outcome_refined') or o.get('outcome')) if o else None
issues=[]; links=[]; seq=0
for folder,it in intel.items():
    cid=folder.split('_')[0]; rr=reason.get(folder,{}); o=outs.get(folder)
    cat=it.get('category'); state=''
    if o and o.get('court'): c=o['court']; state=c[:2].upper() if len(c)>=2 and c[:2].isalpha() else ''
    outcome=oc(o); outcome_doc=outcome in DOCUMENTED
    concl=rr.get('carrier_engineer_conclusions',[]) if rr.get('has_genuine_carrier_conclusion') else []
    seen_mech=set()
    # (a) carrier-position issues from genuine conclusions
    for c in concl:
        stmt=c['statement']
        # require the conclusion to actually concern a damage mechanism (not a bare coverage phrase)
        m=mech_of(stmt, cat)
        patt=dict(MECH).get(m)
        if patt and not re.search(patt, stmt, re.I):  # passage must contain the mechanism it's assigned to
            continue
        if not patt and not re.search(r'business income|loss of income|restoration|interruption|extra expense', stmt, re.I):
            continue  # commercial_bi/other: require a BI/other signal in the passage, else skip
        key=(m, component_of(stmt))
        if key in seen_mech: continue
        seen_mech.add(key); seq+=1
        iid='CE-ISSUE-%04d'%seq
        issues.append({'issue_id':iid,'parent_case_id':folder,'parent_case':cid,'issue_kind':'carrier_position',
          'loss_type':m,'subtype':[t for t in (it.get('damage_profile') or {}) if re.search(dict(MECH).get(m,'.'),t,re.I)] or list(it.get('damage_profile') or {})[:2],
          'disputed_building_component':component_of(stmt),'damage_mechanism':m,
          'carrier_position':{'documented':True,'statement':stmt,'source_file':c.get('file'),'source_page':c.get('page'),'attribution':'DIRECT attributed carrier/engineer conclusion'},
          'policyholder_position':{'documented':False,'inferred':'Insured claims a covered %s loss'%m.replace('_',' ')},
          'engineering_findings':stmt if re.search(r'inspection|investigation|opinion|determined|observed|concluded',stmt,re.I) else '',
          'supporting_evidence_for_carrier':[],'contradictory_evidence':[],
          'relevant_policy_provisions':'VERIFY in the active policy (not in this exhibit)',
          'estimate_disagreements':bool(it.get('scope_terms')),
          'investigation_methods':it.get('recommended_investigation') or [],
          'outcome':{'value':outcome if outcome_doc else ('PENDING/UNRESOLVED' if outcome else 'not harvested'),'source':'documented terminating docket entry' if outcome_doc else 'docket status'},
          'jurisdiction':{'state':state,'binding_status':'VERIFY - district docket, not binding statewide'},
          'source_document':{'file':c.get('file'),'page':c.get('page')},
          'confidence':'SOURCE_ESTABLISHED','verification_status':'SOURCE_EXTRACTED'})
        links.append({'issue_id':iid,'evidence_type':'carrier_conclusion','source_file':c.get('file'),'source_page':c.get('page'),'passage':stmt[:200],'statement_type':'CARRIER_ENGINEER_CONCLUSION'})
    # (b) scope/valuation issue if an estimate is present in the record
    if it.get('scope_terms'):
        seq+=1; iid='CE-ISSUE-%04d'%seq
        issues.append({'issue_id':iid,'parent_case_id':folder,'parent_case':cid,'issue_kind':'scope_valuation',
          'loss_type':cat,'subtype':['repair_vs_replace','disputed_scope'],'disputed_building_component':'per scope line-items',
          'damage_mechanism':cat,'carrier_position':{'documented':bool(concl),'statement':(concl[0]['statement'] if concl else 'NOT_EXTRACTED')},
          'policyholder_position':{'documented':False,'inferred':'Insured disputes the carrier scope/valuation as inadequate'},
          'engineering_findings':'','supporting_evidence_for_carrier':[],'contradictory_evidence':[],
          'relevant_policy_provisions':'RCV/ACV + loss-settlement condition - VERIFY in active policy',
          'estimate_disagreements':True,'estimate_scope_terms':it.get('scope_terms')[:25],
          'investigation_methods':['independent line-item estimate','carrier-vs-independent scope reconciliation','repair-vs-replace determination','code-upgrade (Ordinance & Law) check'],
          'outcome':{'value':outcome if outcome_doc else ('PENDING/UNRESOLVED' if outcome else 'not harvested'),'source':'documented terminating docket entry' if outcome_doc else 'docket status'},
          'jurisdiction':{'state':state,'binding_status':'VERIFY'},
          'source_document':{'file':'estimate exhibit','page':None},
          'confidence':'ESTIMATE_DOCUMENTED','verification_status':'SOURCE_EXTRACTED'})
        links.append({'issue_id':iid,'evidence_type':'estimate_scope','source':'filed estimate exhibit','scope_terms':it.get('scope_terms')[:25]})
# issue relationships: same mechanism + shared denial-ground signal
bymech=collections.defaultdict(list)
grounds_by_case={f:(intel[f].get('denial_grounds') or []) for f in intel}
for iss in issues: bymech[iss['damage_mechanism']].append(iss)
rels=[]
for iss in issues:
    g=set(grounds_by_case.get(iss['parent_case_id'],[]))
    rel=[]
    for other in bymech[iss['damage_mechanism']]:
        if other['issue_id']==iss['issue_id'] or other['parent_case']==iss['parent_case']: continue
        og=set(grounds_by_case.get(other['parent_case_id'],[]))
        shared=g & og
        if shared or other['disputed_building_component']==iss['disputed_building_component']:
            rel.append({'related_issue_id':other['issue_id'],'relation':'same_mechanism'+('+shared_ground' if shared else '+same_component'),'shared_grounds':sorted(shared)})
    if rel: rels.append({'issue_id':iss['issue_id'],'related':rel[:6]})
with open(os.path.join(OUT,'claim_issues.jsonl'),'w',encoding='utf-8') as f:
    for r in issues: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'issue_evidence_links.jsonl'),'w',encoding='utf-8') as f:
    for r in links: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'issue_relationships.jsonl'),'w',encoding='utf-8') as f:
    for r in rels: f.write(json.dumps(r,ensure_ascii=False)+'\n')
kinds=collections.Counter(i['issue_kind'] for i in issues); mechs=collections.Counter(i['damage_mechanism'] for i in issues)
print('ISSUES',len(issues),'| kinds',dict(kinds),'| with documented carrier position',sum(1 for i in issues if i['carrier_position'].get('documented')))
print('  by mechanism',dict(mechs),'| evidence links',len(links),'| issue relationships',len(rels))
print('  parent cases with >=1 issue',len(set(i['parent_case_id'] for i in issues)),'of',len(intel))
