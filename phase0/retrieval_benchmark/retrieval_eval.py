# -*- coding: utf-8 -*-
"""Phase 0 (requirement 5) — retrieval-quality benchmark over the EXISTING TF-IDF hybrid retrieval
(embeddings OFF). Representative questions incl. cross-case/multi-document. Ground-truth relevance is
bootstrapped from structured metadata (mechanism + keyword) and flagged for SME review. Measures
precision@k, recall@k, and source-correctness. Establishes the TF-IDF baseline BEFORE recommending
embeddings. Read-only; imports the shipped retrieval module unchanged."""
import os, sys, json, re
REPO=sys.argv[1] if len(sys.argv)>1 else r"C:\Users\cagha\claim-engine-ai-development"
CODE=os.path.join(REPO,"knowledge-base","knowledge-base","v1.1","code")
DATA=os.path.join(REPO,"knowledge-base","knowledge-base","v1.1","data")
sys.path.insert(0, CODE)
import hybrid_retrieval as HR  # loads claim_issues.jsonl, builds TF-IDF index
issues={i['issue_id']:i for i in [json.loads(l) for l in open(os.path.join(DATA,'claim_issues.jsonl'),encoding='utf-8')]}
def itext(i):
    parts=[str(i.get('damage_mechanism','')),str(i.get('disputed_question','')),
           str((i.get('carrier_position') or {}).get('statement','') if isinstance(i.get('carrier_position'),dict) else i.get('carrier_position','')),
           str(i.get('engineering_findings','')),str(i.get('loss_type',''))]
    return ' '.join(parts).lower()
# Representative question set. relevance = mechanism match AND >=1 keyword present. 'cross_case' flags multi-doc.
Q=[
 {'q':'cosmetic versus functional hail damage to asphalt shingles','mech':'roof_wind_hail','kw':['cosmetic','functional','hail'],'cross_case':True},
 {'q':'wind uplift versus installation defect on the roof','mech':'roof_wind_hail','kw':['wind','uplift','install'],'cross_case':True},
 {'q':'sudden pipe burst versus long-term water seepage','mech':'water_plumbing','kw':['sudden','seepage','long-term','discharge'],'cross_case':True},
 {'q':'hidden water damage and mold from a plumbing leak','mech':'water_plumbing','kw':['mold','leak','hidden','water'],'cross_case':True},
 {'q':'smoke and soot contamination requiring cleaning versus replacement','mech':'fire_smoke','kw':['smoke','soot','clean','replace'],'cross_case':True},
 {'q':'foundation settlement versus covered sudden structural movement','mech':'structural_foundation','kw':['settle','foundation','movement','structural'],'cross_case':True},
 {'q':'carrier denied the claim as wear and tear and deterioration','mech':None,'kw':['wear','deterioration','denied'],'cross_case':True},
 {'q':'competing engineering reports disagree on cause of roof damage','mech':'roof_wind_hail','kw':['engineer','roof'],'cross_case':True},
 {'q':'estimate scope dispute and depreciation on the repair','mech':None,'kw':['estimate','depreciation','scope','xactimate'],'cross_case':True},
 {'q':'business interruption period of restoration dispute','mech':'commercial_bi','kw':['business interruption','restoration','income'],'cross_case':True},
 {'q':'policy exclusion for pre-existing damage','mech':None,'kw':['exclusion','pre-exist','excluded'],'cross_case':True},
 {'q':'roof replacement versus repair for hail bruising','mech':'roof_wind_hail','kw':['replace','repair','bruis','hail'],'cross_case':True},
]
def relevant_set(spec):
    out=set()
    for iid,i in issues.items():
        if spec['mech'] and (i.get('damage_mechanism')!=spec['mech']): continue
        t=itext(i)
        if any(k in t for k in spec['kw']): out.add(iid)
    return out
def ids_from_results(res):
    return [r['issue_id'] for r in (res or []) if isinstance(r,dict) and r.get('issue_id')]
def source_ok(iid):
    i=issues.get(iid,{}); sd=i.get('source_document') or {}
    if isinstance(sd,dict): return bool(sd.get('file') or sd.get('page'))
    cp=i.get('carrier_position') or {}
    return bool(isinstance(cp,dict) and (cp.get('source_file') or cp.get('source_page')))
K=5; RECALLK=10
rows=[]
for spec in Q:
    rel=relevant_set(spec)
    # pure TF-IDF (no structured filter) and hybrid (with mechanism filter)
    res_pure=HR.search(spec['q'], top=RECALLK)
    res_hyb =HR.search(spec['q'], mechanism=spec['mech'], top=RECALLK) if spec['mech'] else res_pure
    pure_ids=ids_from_results(res_pure); hyb_ids=ids_from_results(res_hyb)
    def prec_at_k(ids): return (sum(1 for x in ids[:K] if x in rel)/K) if ids else 0.0
    def recall_at_k(ids): return (len(set(ids[:RECALLK])&rel)/len(rel)) if rel else None
    src=[source_ok(x) for x in hyb_ids[:K]]
    rows.append({'q':spec['q'],'relevant_count':len(rel),
      'pure_tfidf_precision@5':round(prec_at_k(pure_ids),2),
      'hybrid_precision@5':round(prec_at_k(hyb_ids),2),
      'hybrid_recall@10':(round(recall_at_k(hyb_ids),2) if recall_at_k(hyb_ids) is not None else None),
      'source_correct@5':round(sum(src)/len(src),2) if src else None,
      'returned':len(hyb_ids)})
def avg(key):
    vals=[r[key] for r in rows if r[key] is not None]
    return round(sum(vals)/len(vals),3) if vals else None
summary={'questions':len(Q),'embeddings_enabled':HR.retrieval_methods().get('embeddings_semantic',False),
 'avg_pure_tfidf_precision@5':avg('pure_tfidf_precision@5'),'avg_hybrid_precision@5':avg('hybrid_precision@5'),
 'avg_hybrid_recall@10':avg('hybrid_recall@10'),'avg_source_correct@5':avg('source_correct@5'),
 'ground_truth':'BOOTSTRAP (metadata-derived; FLAG FOR SME REVIEW — not independently verified)'}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'retrieval_baseline.json')
json.dump({'summary':summary,'per_question':rows},open(out,'w',encoding='utf-8'),indent=2)
print('RETRIEVAL BASELINE (embeddings =',summary['embeddings_enabled'],'):')
print('  avg pure-TFIDF precision@5:',summary['avg_pure_tfidf_precision@5'])
print('  avg hybrid   precision@5:',summary['avg_hybrid_precision@5'])
print('  avg hybrid   recall@10  :',summary['avg_hybrid_recall@10'])
print('  avg source-correct@5    :',summary['avg_source_correct@5'])
print('  (ground truth is BOOTSTRAP, flagged for SME review)')
print('wrote',out)
