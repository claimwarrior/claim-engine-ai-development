# -*- coding: utf-8 -*-
"""Phase 3 - causation & technical reasoning library. Builds damage_mechanisms.jsonl,
competing_hypotheses.jsonl, technical_investigation_methods.jsonl, mechanism_evidence_requirements.jsonl
from the playbooks + the competing-hypotheses knowledge, each with provenance labels and historical case
references where the issue data supports them. Technical content = general_technical_guidance (requires
expert review); historical refs are real case ids only."""
import os, sys, json, collections
PBPATH=sys.argv[1]; CHPATH=sys.argv[2]; ISSUES=sys.argv[3]; OUT=sys.argv[4]
sys.path.insert(0, CHPATH)
import competing_hypotheses as CH
pbs=[json.loads(l) for l in open(PBPATH,encoding='utf-8')]
issues=[json.loads(l) for l in open(ISSUES,encoding='utf-8')]
cases_by_mech=collections.defaultdict(set)
for i in issues:
    if (i.get('carrier_position') or {}).get('documented'): cases_by_mech[i['damage_mechanism']].add(i['parent_case'])
# inspector / engineer / estimator questions per mechanism (authored general guidance)
Q={'roof_wind_hail':{'inspector':['Was the roof walked on-roof (not desk/aerial)?','Test-square count and locations per slope?','Collateral soft-metal spatter at the same elevation?'],'engineer':['Mat fracture (tactile) vs surface indentation documented?','Hail size vs the covering ASTM rating?','ASCE 7 zone pattern vs field-wide?'],'estimator':['Repairability per slope (density/brittleness)?','Matching obligation under policy/state?','Code-upgrade line items?']},
 'water_plumbing':{'inspector':['Moisture-meter mapping done; Cat 1/2/3 class?','Tide lines/staining vs clean break?','Source identified and isolated?'],'engineer':['Sudden & accidental vs long-term seepage determination?','Pipe age/material and failure mode?','Date-of-onset basis?'],'estimator':['Drying logs (IICRC S500) justify mitigation?','Repair vs replace per material saturation?','Mold sublimit applied?']},
 'fire_smoke':{'inspector':['Soot continuity mapped from origin?','HVAC returns/ducts sampled?','Odor persistence after test-cleaning?'],'engineer':['NFPA 921 origin & cause?','Chloride/corrosive-byproduct testing?','Char depth vs member capacity?'],'estimator':['Cleaning vs replacement test results?','Contents/HVAC cleaning vs replacement?','Ordinance & Law code-upgrade?']},
 'structural_foundation':{'inspector':['Relative-elevation survey performed?','Crack width/pattern and monitoring?','Site drainage/grading observed?'],'engineer':['Sudden cause vs long-term settlement basis?','Geotechnical soils analysis?','Plumbing-leak correlation?'],'estimator':['Repair vs underpinning scope?','Cosmetic vs structural crack repair?','Engineering-directed scope?']},
 'commercial_bi':{'inspector':['Physical loss documented as the BI trigger?','Restoration timeline vs claimed period?'],'engineer':['Cause of the physical loss?','Reasonable restoration schedule?'],'estimator':['Income-loss model and assumptions?','Extra-expense necessity?','Inventory valuation basis?']}}
mechs=[]; methods={}; evreq=[]
for p in pbs:
    m=p['applicable_mechanisms'][0]; refs=sorted(cases_by_mech.get(m,set()))[:8]
    mechs.append({'mechanism_id':'DM-'+p['playbook_id'].split('-',1)[1],'loss_category':p['loss_category'],'damage_mechanism':m,
      'disputed_issue':p['title'],
      'technical_explanation':'Distinguishes %s from its alternatives using observable indicators + loss-appropriate testing.'%p['title'].lower(),
      'observable_indicators':p['relevant_evidence'],'alternative_explanations':p['competing_explanations'],
      'testing_methods':p['investigation_methods'],'evidence_to_distinguish_causes':p['relevant_evidence'],
      'evidence_limitations':p['technical_limitations'],
      'questions_for_inspectors':Q.get(m,{}).get('inspector',[]),'questions_for_engineers':Q.get(m,{}).get('engineer',[]),'questions_for_estimators':Q.get(m,{}).get('estimator',[]),
      'historical_case_references':refs,
      'provenance':('general_technical_guidance + historical_case_references' if refs else 'general_technical_guidance (requires expert review)')})
    for meth in p['investigation_methods']:
        methods.setdefault(meth,{'method':meth,'applies_to_mechanisms':set(),'establishes':'helps distinguish competing causes for this mechanism','provenance':'general_technical_guidance'})
        methods[meth]['applies_to_mechanisms'].add(m)
    evreq.append({'mechanism_id':'DM-'+p['playbook_id'].split('-',1)[1],'damage_mechanism':m,'disputed_issue':p['title'],
      'evidence_required_to_distinguish':p['relevant_evidence'],'evidence_gaps':p['evidence_gaps'],'provenance':'general_technical_guidance'})
# competing hypotheses per mechanism (from the knowledge module)
hyps=[]
for m in ['roof_wind_hail','water_plumbing','fire_smoke','structural_foundation','commercial_bi']:
    for h in CH.hypotheses(m):
        hh=dict(h); hh['damage_mechanism']=m; hyps.append(hh)
with open(os.path.join(OUT,'damage_mechanisms.jsonl'),'w',encoding='utf-8') as f:
    for r in mechs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'competing_hypotheses.jsonl'),'w',encoding='utf-8') as f:
    for r in hyps: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'technical_investigation_methods.jsonl'),'w',encoding='utf-8') as f:
    for v in methods.values(): v['applies_to_mechanisms']=sorted(v['applies_to_mechanisms']); f.write(json.dumps(v,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'mechanism_evidence_requirements.jsonl'),'w',encoding='utf-8') as f:
    for r in evreq: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('MECHANISMS',len(mechs),'| competing hypotheses',len(hyps),'| investigation methods',len(methods),'| evidence-requirement records',len(evreq))
