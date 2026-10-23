# -*- coding: utf-8 -*-
"""v1.2.1 Phase 7 - completion manifest for ALL 359 cases. Extraction-completion status ONLY; it is
deliberately independent of verification status (every proposition remains SOURCE_EXTRACTED / not
expert-verified). Statuses: FULLY_EXTRACTED (dispute captured from carrier/engineer AND policyholder
sides plus >=1 corroborating type) | PARTIALLY_EXTRACTED (substantive props but one side missing) |
SOURCE_LIMITED (1-2 props, no carrier/engineer/court) | REFERENCE_ONLY (docs present, nothing
substantive extractable) | SOURCE_UNAVAILABLE (no source document on disk)."""
import os, sys, json, csv, collections
STATS=sys.argv[1]; PROPS=sys.argv[2]; OUT=sys.argv[3]
stats={json.loads(l)['case_id']:json.loads(l) for l in open(STATS,encoding='utf-8')}
props=[json.loads(l) for l in open(PROPS,encoding='utf-8')]
bycase=collections.defaultdict(lambda:collections.Counter())
for p in props: bycase[p['case_id']][p['statement_type']]+=1
rows=[]
for cid,st in stats.items():
    c=bycase.get(cid,collections.Counter()); n=sum(c.values())
    has_carrier=c['CARRIER_STATEMENT']+c['ENGINEER_OPINION']>0
    has_ph=c['POLICYHOLDER_ALLEGATION']>0
    has_court=c['COURT_FINDING']+c['COURT_PROCEDURAL_RULING']+c['DOCUMENTED_OUTCOME']>0
    has_corrob=c['INSPECTION_OBSERVATION']+c['ESTIMATE_FINDING']+c['EXPERT_OPINION']+c['POLICY_LANGUAGE']>0
    if st['num_documents']==0: status='SOURCE_UNAVAILABLE'
    elif n==0: status='REFERENCE_ONLY'
    elif has_carrier and has_ph and (has_corrob or has_court): status='FULLY_EXTRACTED'
    elif (has_carrier or has_ph or has_court) and n>=3: status='PARTIALLY_EXTRACTED'
    elif n<=2 and not (has_carrier or has_court): status='SOURCE_LIMITED'
    else: status='PARTIALLY_EXTRACTED'
    rows.append({'case_id':cid,'num_source_documents':st['num_documents'],'propositions_extracted':n,
      'has_carrier_or_engineer':has_carrier,'has_policyholder':has_ph,'has_court':has_court,
      'statement_types_present':sorted(c.keys()),
      'extraction_completion_status':status,
      'verification_status':'SOURCE_EXTRACTED (automated, not expert-verified)',
      'note':'Extraction completion is independent of verification; no proposition here is expert-approved.'})
# write jsonl + csv + md summary
with open(os.path.join(OUT,'CASE_EXTRACTION_COMPLETION_MANIFEST.jsonl'),'w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'CASE_EXTRACTION_COMPLETION_MANIFEST.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['case_id','num_source_documents','propositions_extracted','has_carrier_or_engineer','has_policyholder','has_court','extraction_completion_status','verification_status'])
    for r in rows: w.writerow([r['case_id'],r['num_source_documents'],r['propositions_extracted'],r['has_carrier_or_engineer'],r['has_policyholder'],r['has_court'],r['extraction_completion_status'],'SOURCE_EXTRACTED'])
sc=collections.Counter(r['extraction_completion_status'] for r in rows)
md=['# Case Extraction Completion Summary (v1.2.1)','',f'Total cases: {len(rows)}','',
 '| Status | Cases | Meaning |','|---|---|---|',
 f'| FULLY_EXTRACTED | {sc["FULLY_EXTRACTED"]} | Dispute captured from carrier/engineer AND policyholder sides + corroborating material |',
 f'| PARTIALLY_EXTRACTED | {sc["PARTIALLY_EXTRACTED"]} | Substantive propositions extracted; one side or dimension not present in the filed exhibits |',
 f'| SOURCE_LIMITED | {sc["SOURCE_LIMITED"]} | Only 1-2 substantive statements available in the source |',
 f'| REFERENCE_ONLY | {sc["REFERENCE_ONLY"]} | Documents present but nothing substantive extractable (docket/procedural shells) |',
 f'| SOURCE_UNAVAILABLE | {sc["SOURCE_UNAVAILABLE"]} | No source document on disk for this case |','',
 '**Extraction completion is reported separately from verification.** Every extracted proposition is',
 '`SOURCE_EXTRACTED` (automated classification). None is expert-verified. FULLY_EXTRACTED means the',
 'source material was fully mined, NOT that its content has been validated by a human expert.']
open(os.path.join(OUT,'CASE_EXTRACTION_SUMMARY.md'),'w',encoding='utf-8').write('\n'.join(md))
print('MANIFEST: 359 cases ->',dict(sc.most_common()))
