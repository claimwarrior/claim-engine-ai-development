# -*- coding: utf-8 -*-
"""v1.2.1 Phase 1-2 - derive issues from the full propositions. PRESERVES existing v1.2 issue IDs and ADDS
new ones (CE-ISSUE2-*) for distinct (case, mechanism) disputes established by a carrier/engineer statement,
policyholder allegation, or court finding. Processes the 89 previously-empty cases and deepens the 270.
A case with only policy/other propositions (no dispute) yields NO issue (reference-only)."""
import os, sys, re, json, collections
FULL=sys.argv[1]; EXIST=sys.argv[2]; OUT=sys.argv[3]
props=[json.loads(l) for l in open(FULL,encoding='utf-8')]
existing=[json.loads(l) for l in open(EXIST,encoding='utf-8')]
DQ={'roof_wind_hail':'Whether the roof/wind/hail damage was caused by a covered event or by deterioration/installation.',
 'water_plumbing':'Whether the water damage was a covered sudden discharge or excluded long-term seepage/wear.',
 'fire_smoke':'Whether the smoke/soot damage is covered fire-related contamination or pre-existing/cosmetic.',
 'structural_foundation':'Whether the movement/cracking was a covered sudden cause or excluded settlement.',
 'commercial_bi':'Whether the business-interruption loss falls within the covered period of restoration.',
 'other_losses':'The disputed cause/scope of the claimed loss.'}
DISPUTE_TYPES={'CARRIER_STATEMENT','ENGINEER_OPINION','POLICYHOLDER_ALLEGATION','COURT_FINDING'}
# existing issues keyed by (case, mechanism, kind) to avoid duplicates
have=set()
for i in existing: have.add((i['parent_case_id'], i['damage_mechanism'], i.get('issue_kind')))
by_case=collections.defaultdict(list)
for p in props: by_case[p['case_id']].append(p)
new=[]; seq=0
for case, cps in by_case.items():
    # group dispute-bearing propositions by mechanism
    mechs=collections.defaultdict(list)
    for p in cps:
        if p['statement_type'] in DISPUTE_TYPES and p.get('relevant_damage_mechanism'):
            mechs[p['relevant_damage_mechanism']].append(p)
    for m, mps in mechs.items():
        if (case, m, 'carrier_position') in have: continue   # already covered in v1.2
        # require at least one carrier/engineer OR a policyholder allegation + the mechanism
        carrier=[p for p in mps if p['statement_type'] in ('CARRIER_STATEMENT','ENGINEER_OPINION')]
        alleg=[p for p in mps if p['statement_type']=='POLICYHOLDER_ALLEGATION']
        if not carrier and not alleg: continue
        seq+=1; iid='CE-ISSUE2-%04d'%seq
        cp=carrier[0] if carrier else None
        new.append({'issue_id':iid,'parent_case_id':case,'parent_case':case.split('_')[0],
          'issue_kind':'carrier_position' if carrier else 'disputed_position',
          'loss_type':m,'damage_mechanism':m,'disputed_question':DQ.get(m,DQ['other_losses']),
          'disputed_building_component':'per source statements','subtype':[],
          'carrier_position':{'documented':bool(carrier),'statement':(cp['factual_or_technical_statement'] if cp else 'NOT_EXTRACTED'),
             'source_file':(cp['source_document'] if cp else None),'source_page':(cp['source_page'] if cp else None),
             'statement_type':(cp['statement_type'] if cp else None)},
          'policyholder_position':{'documented':bool(alleg),'statement':(alleg[0]['factual_or_technical_statement'] if alleg else 'inferred: covered %s loss'%m.replace('_',' '))},
          'engineering_findings':(cp['factual_or_technical_statement'] if cp and cp['statement_type']=='ENGINEER_OPINION' else ''),
          'supporting_evidence_proposition_ids':[p['proposition_id'] for p in mps[:8]],
          'investigation_methods':[],'estimate_disagreements':any(p['statement_type']=='ESTIMATE_FINDING' for p in cps),
          'outcome':{'value':next((p['factual_or_technical_statement'][:80] for p in cps if p['statement_type']=='DOCUMENTED_OUTCOME'),None),'source':'documented' if any(p['statement_type']=='DOCUMENTED_OUTCOME' for p in cps) else 'not in these exhibits'},
          'jurisdiction':{'state':'','binding_status':'VERIFY'},
          'source_document':{'file':(cp['source_document'] if cp else (alleg[0]['source_document'] if alleg else None)),'page':(cp['source_page'] if cp else (alleg[0]['source_page'] if alleg else None))},
          'confidence':('SOURCE_ESTABLISHED' if carrier else 'ALLEGATION_ONLY'),'verification_status':'SOURCE_EXTRACTED','origin':'v1.2.1_expansion'})
        have.add((case, m, 'carrier_position'))
# write combined (existing preserved + new)
with open(os.path.join(OUT,'claim_issues_v121.jsonl'),'w',encoding='utf-8') as f:
    for i in existing: f.write(json.dumps(i,ensure_ascii=False)+'\n')
    for i in new: f.write(json.dumps(i,ensure_ascii=False)+'\n')
allcases=set(i['parent_case_id'] for i in existing)|set(i['parent_case_id'] for i in new)
print('ISSUES: existing',len(existing),'+ new',len(new),'= ',len(existing)+len(new))
print('  new issues in previously-empty cases + deepened cases | cases with >=1 issue now:',len(allcases))
print('  new issues with documented carrier position:',sum(1 for i in new if i['carrier_position']['documented']))
