# -*- coding: utf-8 -*-
"""Phase 0 (item 0-2) — (1) export a stratified gold-set WORKSHEET for SME validation, and (2) run a
classifier↔data CONSISTENCY check (re-run classify13 on each shipped passage and compare to the shipped
label). Consistency measures determinism/drift, NOT accuracy — accuracy requires SME gold labels, which
the worksheet collects. No model is run; no data is mutated. AI labels are never treated as ground truth."""
import os, sys, json, collections, random
REPO=sys.argv[1] if len(sys.argv)>1 else r"C:\Users\cagha\claim-engine-ai-development"
sys.path.insert(0, os.path.join(REPO,"pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classify13 as C
from eval_harness import score
V13=os.path.join(REPO,"knowledge-base","knowledge-base","v1.3","Claim-Engine-Knowledge-Base-v1.3-Expansion")
props=[json.loads(l) for l in open(os.path.join(V13,"03_Evidence_Propositions","evidence_propositions_v13.jsonl"),encoding='utf-8')]
ADVERSARIAL={'COURT_FINDING','COURT_REPORTED_CARRIER_POSITION','DOCUMENTED_OUTCOME','CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','POLICYHOLDER_ALLEGATION'}
# ---- consistency: re-classify stored passage with classify13, using content_document_type for context ----
pairs=[]
for p in props:
    txt=p.get('factual_or_technical_statement') or ''
    is_court=(p.get('content_document_type')=='COURT_DECISION')
    is_carrier=(p.get('content_document_type')=='CARRIER_LETTER')
    pred=C.classify(txt, doc_is_court=is_court, doc_is_carrier=is_carrier)
    pairs.append({'proposition_id':p['proposition_id'],'predicted_label':pred,'gold_label':p['statement_type'],  # shipped label as reference
                  'reproduced':pred==p['statement_type']})
reproduced=sum(1 for x in pairs if x['reproduced'])
consistency=score(pairs)  # here gold_label=shipped, predicted=re-classified -> reproduction, NOT accuracy
# ---- stratified gold-set worksheet (for SME) ----
random.seed(7)
by=collections.defaultdict(list)
for p in props: by[p['statement_type']].append(p)
sample=[]
for t,lst in by.items():
    k=min(len(lst), max(3, round(60*len(lst)/len(props))))  # proportional, >=3/type
    sample.extend(random.sample(lst,min(k,len(lst))))
worksheet=[]
for p in sample:
    worksheet.append({'passage_id':p['proposition_id'],'case_id':p['case_id'],'document_id':p.get('document_id'),
      'source_page':p.get('source_page'),'content_document_type':p.get('content_document_type'),
      'passage_text':(p.get('factual_or_technical_statement') or '')[:300],
      'pipeline_label':p['statement_type'],
      'gold_label':'',        # <- SME fills: the correct statement_type (or INSUFFICIENT)
      'sme_reviewer':'','sme_credential':'','review_notes':'',
      'adversarial':p['statement_type'] in ADVERSARIAL,
      'label_status':'UNVALIDATED_PIPELINE_OUTPUT'})
D=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(D,'GOLDSET_WORKSHEET.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(w,ensure_ascii=False) for w in worksheet))
json.dump({'consistency_check':{'propositions':len(props),'reproduced':reproduced,
    'reproduction_rate':round(reproduced/len(props),3),'macro_f1_reproduction':consistency['macro_f1'],
    'honesty_critical_reproduction_confusions':consistency['honesty_critical_confusions'],
    'note':'Reproduction rate = classify13 on the stored passage reproduces the shipped label. Measures determinism/drift, NOT accuracy.'},
   'goldset_worksheet':{'sampled':len(worksheet),'adversarial':sum(1 for w in worksheet if w['adversarial']),
    'file':'GOLDSET_WORKSHEET.jsonl','instructions':'SME fills gold_label + credential; AI/pipeline labels are NOT ground truth.'}},
  open(os.path.join(D,'extraction_consistency.json'),'w',encoding='utf-8'),indent=2)
print('CONSISTENCY (classify13 reproduces shipped label on stored passage):')
print('  reproduction rate: %.1f%% (%d/%d)'%(100*reproduced/len(props),reproduced,len(props)))
print('  honesty-critical reproduction confusions:',consistency['honesty_critical_confusions'])
print('  NOTE: this is determinism/drift, NOT accuracy (accuracy needs SME gold labels).')
print('GOLDSET worksheet: %d passages (%d adversarial) -> GOLDSET_WORKSHEET.jsonl (awaiting SME gold_label)'%(len(worksheet),sum(1 for w in worksheet if w['adversarial'])))
