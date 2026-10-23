# -*- coding: utf-8 -*-
"""v1.3 Phase 1 - KNOWLEDGE_EXPANSION_TARGET_MATRIX. Aggregates the EXISTING v1.2.1 KB by damage
mechanism and computes evidence coverage + the gap vs the v1.3 acquisition targets. A targeting tool,
not an audit - honest counts straight from the v1.2.1 files."""
import os, sys, json, csv, collections
V=sys.argv[1]; OUT=sys.argv[2]
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')]
props=jl(os.path.join(V,'03_Evidence_Intelligence','evidence_propositions_v121.jsonl'))
issues=jl(os.path.join(V,'02_Issue_Level_Intelligence','claim_issues_v121.jsonl'))
# case -> mechanism (from issues; fall back to dominant proposition mechanism)
case_mech={}
for i in issues:
    m=i.get('damage_mechanism') or 'other_losses'
    case_mech.setdefault(i['parent_case_id'],collections.Counter())[m]+=1
prop_case_mech=collections.defaultdict(collections.Counter)
for p in props:
    m=p.get('relevant_damage_mechanism')
    if m: prop_case_mech[p['case_id']][m]+=1
dominant={}
for c in set(list(case_mech)+list(prop_case_mech)):
    cnt=case_mech.get(c,collections.Counter())+prop_case_mech.get(c,collections.Counter())
    dominant[c]=cnt.most_common(1)[0][0] if cnt else 'other_losses'
TARGET={'roof_wind_hail':300,'water_plumbing':300,'fire_smoke':200,'structural_foundation':100,'commercial_bi':100,'other_losses':0}
LABEL={'roof_wind_hail':'Roof / Wind / Hail','water_plumbing':'Water / Plumbing','fire_smoke':'Fire / Smoke','structural_foundation':'Structural / Foundation','commercial_bi':'Commercial / BI','other_losses':'Other property'}
rows=[]
for m in ['roof_wind_hail','water_plumbing','fire_smoke','structural_foundation','commercial_bi','other_losses']:
    mcases=[c for c,mm in dominant.items() if mm==m]
    mprops=[p for p in props if p.get('relevant_damage_mechanism')==m]
    missue=[i for i in issues if (i.get('damage_mechanism') or 'other_losses')==m]
    carrier=sum(1 for p in mprops if p['statement_type'] in ('CARRIER_STATEMENT',))
    eng=sum(1 for p in mprops if p['statement_type']=='ENGINEER_OPINION')
    est=sum(1 for p in mprops if p['statement_type']=='ESTIMATE_FINDING')
    outc=sum(1 for p in mprops if p['statement_type'] in ('DOCUMENTED_OUTCOME','COURT_FINDING'))
    carrier_pos_issues=sum(1 for i in missue if (i.get('carrier_position') or {}).get('documented'))
    tgt=TARGET[m]; gap=max(0,tgt-len(mcases))
    # priority: thin carrier/engineering evidence + large gap => High
    evidence_density=(carrier+eng+est)/max(1,len(mcases))
    if m=='other_losses': pri='FLEXIBLE (no fixed target)'
    elif len(mcases)<15 and tgt>0: pri='HIGH'          # near-empty category = top gap
    elif gap>=200 or (gap>=100 and evidence_density<8): pri='HIGH'
    elif gap>=80: pri='MEDIUM'
    else: pri='LOWER'
    rows.append({'target_area':LABEL[m],'mechanism':m,'existing_cases':len(mcases),'existing_issues':len(missue),
      'existing_evidence_props':len(mprops),'existing_carrier_position_props':carrier,
      'existing_carrier_position_issues':carrier_pos_issues,'existing_engineering_report_props':eng,
      'existing_estimate_props':est,'existing_outcome_props':outc,'v13_target_cases':tgt,
      'knowledge_gap_cases':gap,'evidence_density_per_case':round(evidence_density,1),'acquisition_priority':pri})
cols=['target_area','mechanism','existing_cases','existing_issues','existing_evidence_props','existing_carrier_position_props','existing_carrier_position_issues','existing_engineering_report_props','existing_estimate_props','existing_outcome_props','v13_target_cases','knowledge_gap_cases','evidence_density_per_case','acquisition_priority']
with open(OUT,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in rows: w.writerow(r)
print('MATRIX written:',OUT)
for r in rows: print(' %-24s cases=%-3d props=%-4d carrier=%-3d eng=%-3d est=%-3d out=%-2d gap=%-3d pri=%s'%(r['target_area'],r['existing_cases'],r['existing_evidence_props'],r['existing_carrier_position_props'],r['existing_engineering_report_props'],r['existing_estimate_props'],r['existing_outcome_props'],r['knowledge_gap_cases'],r['acquisition_priority']))
print('TOTAL existing cases mapped:',len(dominant))
