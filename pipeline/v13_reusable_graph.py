# -*- coding: utf-8 -*-
"""v1.3 Phases 13-15 - reusable intelligence, case-relationship graph (dedup/overlap), coverage update.
Reusable lessons label each as Historical fact / Transferable inference / General technical guidance /
AI-derived hypothesis (never equated). Case graph links duplicate/related litigation. Coverage recomputes
the target matrix with the newly accepted cases folded in."""
import os, sys, json, re, csv, collections, difflib
BASE=sys.argv[1]
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
props=jl(os.path.join(BASE,'intel','evidence_propositions_v13.jsonl'))
issues=jl(os.path.join(BASE,'intel','claim_issues_v13.jsonl'))
accepted=jl(os.path.join(BASE,'ACCEPTED_CASES.jsonl'))
# ---------- reusable intelligence ----------
TECH={'granule loss':r'granule loss','mat fracture':r'mat fractur','hail spatter/bruising':r'spatter|bruis','creased/torn (wind)':r'creas|torn shingle|lifted shingle','moisture reading':r'moisture (reading|content|level)','soot/char (fire)':r'soot|char\b|smoke residue','corrosion':r'corros','cracking (structural)':r'\bcrack','wear/deterioration':r'wear and tear|deterioration'}
INV={'site inspection':r'site (visit|inspection)|upon inspection|physically inspect','photo documentation':r'photograph|photo \d|figure \d','lab/testing':r'laborator|test(ing|ed)|sample','weather data':r'weather (data|report|station)|NOAA|meteorolog','engineering report':r'engineering (report|analysis)|forensic'}
EST={'Xactimate':r'xactimate','RCV/ACV depreciation':r'\bRCV\b|\bACV\b|depreciat|replacement cost|actual cash value','overhead & profit':r'overhead and profit|\bO&P\b','scope/line-item':r'line item|scope of (repair|work)|omitted'}
def mine(group,inds,kind,prefix,klabel):
    rows=[]; i=0
    for label,pat in inds.items():
        hits=[p for p in props if p['statement_type'] in group and re.search(pat,p['factual_or_technical_statement'],re.I)]
        if not hits: continue
        cases=sorted(set(p['case_id'] for p in hits)); i+=1
        rows.append({'lesson_id':'%s-%03d'%(prefix,i),'category':kind,'indicator':label,'observed_in_propositions':len(hits),'observed_in_cases':len(cases),'example_proposition_ids':[p['proposition_id'] for p in hits[:5]],'example_cases':cases[:5],'knowledge_class':klabel,'reusable_note':'Recurring %s signal across accepted cases; investigative prompt - VERIFY against the live claim.'%kind.replace('_',' '),'verification_status':'AI_DERIVED'})
    return rows
ENG={'CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED'}
tech=mine(ENG|{'INSPECTION_OBSERVATION','EXPERT_OPINION','CARRIER_STATEMENT'},TECH,'technical','CE3-TECH','Transferable inference')
inv=mine(ENG|{'INSPECTION_OBSERVATION','EXPERT_OPINION'},INV,'investigation','CE3-INV','Transferable inference')
est=mine({'ESTIMATE_FINDING','CARRIER_STATEMENT'},EST,'estimate_dispute','CE3-EST','Transferable inference')
# carrier dispute lessons (what the carrier actually took) - Historical fact, per case
carr=[]; ci=0
for i in issues:
    cp=i.get('carrier_position') or {}
    if cp.get('documented') and cp.get('statement'):
        ci+=1; carr.append({'lesson_id':'CE3-CARR-%03d'%ci,'category':'carrier_dispute','case_id':i['parent_case_id'],'mechanism':i['damage_mechanism'],'carrier_position':cp['statement'][:220],'via':cp.get('via'),'knowledge_class':'Historical fact','source_document_id':cp.get('source_document_id'),'verification_status':'SOURCE_EXTRACTED'})
# litigation lessons (what the court actually determined) - Historical fact
lit=[]; li=0
for i in issues:
    if i.get('court_finding') or i.get('documented_outcome'):
        li+=1; lit.append({'lesson_id':'CE3-LIT-%03d'%li,'category':'litigation','case_id':i['parent_case_id'],'mechanism':i['damage_mechanism'],'court_finding':i.get('court_finding'),'documented_outcome':i.get('documented_outcome'),'knowledge_class':'Historical fact','note':'Court/docket statement; not legal advice; confirm binding status by jurisdiction.','verification_status':'SOURCE_EXTRACTED'})
# strategy lessons - AI-derived hypothesis, only where competing technical evidence exists
strat=[]; si=0
for i in issues:
    if i.get('competing_technical_evidence'):
        si+=1; strat.append({'lesson_id':'CE3-STRAT-%03d'%si,'category':'strategy','case_id':i['parent_case_id'],'mechanism':i['damage_mechanism'],'hypothesis':'Where carrier and independent technical findings conflict on %s, targeted re-inspection/testing of the disputed indicator is the pivotal step.'%i['damage_mechanism'].replace('_',' '),'knowledge_class':'AI-derived hypothesis','verification_status':'AI_DERIVED'})
reuse=tech+inv+est+carr+lit+strat
I=os.path.join(BASE,'intel')
def dump(name,rows): open(os.path.join(I,name),'w',encoding='utf-8').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows))
dump('technical_lessons_v13.jsonl',tech); dump('investigation_lessons_v13.jsonl',inv); dump('estimate_dispute_lessons_v13.jsonl',est)
dump('carrier_dispute_lessons_v13.jsonl',carr); dump('litigation_lessons_v13.jsonl',lit); dump('strategy_lessons_v13.jsonl',strat)
dump('reusable_claim_intelligence_v13.jsonl',reuse)
# ---------- case relationship graph (Phase 14 dedup/overlap) ----------
# identity key from the PACER path embedded in downloaded filenames: gov.uscourts.<court>.<docketnum>
docman=jl(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'))
pacer_by_case={}
for d in docman:
    m=re.search(r'gov\.uscourts\.([a-z]+)\.(\d+)',d.get('local_relative_path','') or '')
    if m and d['case_id'] not in pacer_by_case: pacer_by_case[d['case_id']]=(m.group(1),m.group(2))
def norm(n): return re.sub(r'[^a-z0-9 ]','',(n or '').lower()).strip()
edges=[]; eid=0
cases=[(a['case_id'],norm(a.get('caseName')),a.get('docket_id'),pacer_by_case.get(a['case_id'])) for a in accepted]
name_enriched=sum(1 for c in cases if c[1])
for i in range(len(cases)):
    for j in range(i+1,len(cases)):
        a,b=cases[i],cases[j]
        # exact PACER court+docket duplicate (same underlying federal case)
        if a[3] and b[3] and a[3]==b[3]:
            eid+=1; edges.append({'edge_id':'CE3-EDGE-%04d'%eid,'case_a':a[0],'case_b':b[0],'relationship':'DUPLICATE_DOCKET','evidence':'identical gov.uscourts court+docket','note':'Same underlying federal docket; link, do not double-count.'})
            continue
        # name-based overlap ONLY when BOTH names are present (empty names are never 'similar')
        if a[1] and b[1]:
            ratio=difflib.SequenceMatcher(None,a[1],b[1]).ratio()
            if ratio>=0.86:
                eid+=1; edges.append({'edge_id':'CE3-EDGE-%04d'%eid,'case_a':a[0],'case_b':b[0],'relationship':'RELATED_OR_DUPLICATE_UNDERLYING_CLAIM','name_similarity':round(ratio,3),'note':'High case-name similarity; linked rather than treated as independent.'})
open(os.path.join(BASE,'CASE_RELATIONSHIP_GRAPH.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(e,ensure_ascii=False) for e in edges))
print('  [graph] name-enriched cases:',name_enriched,'/',len(cases),'| edges:',len(edges),'(name-overlap detection deferred until case names enriched on quota reset)' if name_enriched==0 else '')
# ---------- coverage update (Phase 15) ----------
TARGET={'roof_wind_hail':300,'water_plumbing':300,'fire_smoke':200,'structural_foundation':100,'commercial_bi':100,'other_losses':0}
cov=[]
for m,tgt in TARGET.items():
    mcases=[a for a in accepted if a.get('category')==m]
    mprops=[p for p in props if p.get('relevant_damage_mechanism')==m]
    cov.append({'mechanism':m,'v13_target':tgt,'new_accepted_cases':len(mcases),'new_evidence_props':len(mprops),'new_carrier_props':sum(1 for p in mprops if p['statement_type']=='CARRIER_STATEMENT'),'new_engineer_props':sum(1 for p in mprops if p['statement_type'] in ENG),'new_estimate_props':sum(1 for p in mprops if p['statement_type']=='ESTIMATE_FINDING'),'remaining_gap':max(0,tgt-len(mcases))})
with open(os.path.join(BASE,'KNOWLEDGE_EXPANSION_TARGET_MATRIX.csv'),'a',newline='',encoding='utf-8') as f:
    f.write('\n# --- v1.3 ACQUISITION UPDATE (new accepted cases) ---\n')
    w=csv.DictWriter(f,fieldnames=['mechanism','v13_target','new_accepted_cases','new_evidence_props','new_carrier_props','new_engineer_props','new_estimate_props','remaining_gap']); w.writeheader()
    for r in cov: w.writerow(r)
print('REUSABLE:',len(reuse),'(tech%d inv%d est%d carr%d lit%d strat%d) | GRAPH edges:%d | coverage rows:%d'%(len(tech),len(inv),len(est),len(carr),len(lit),len(strat),len(edges),len(cov)))
