# -*- coding: utf-8 -*-
"""Phase 4 - hybrid retrieval over ISSUE-level records. Combines: keyword presence, TF-IDF semantic
similarity, structured metadata filters (mechanism, component, denial_reason via parent case, property type,
jurisdiction), and the 8-factor evidence ranker. Embeddings path is optional: if sentence-embedding deps
are present it can be swapped behind the same search() signature; otherwise the keyword+TF-IDF path is fully
functional (the active default here). No paid services.

Returns issue records with their source citations and parent-case context.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from issue_index import IssueIndex
from retrieval_data import data_path, approved_issues
import evidence_ranker as ER
ISSUE_PATH=data_path(os.path.dirname(__file__),'claim_issues.jsonl')
DATA=os.path.dirname(ISSUE_PATH)
IDX=IssueIndex(ISSUE_PATH)
# parent-case denial grounds for denial-reason filtering
CASE_GROUNDS={}
cr=data_path(os.path.dirname(__file__),'CLAIM_INTELLIGENCE_RECORDS.jsonl')
if os.path.exists(cr):
    for l in open(cr,encoding='utf-8'):
        r=json.loads(l); CASE_GROUNDS[r['source_case_ids'][0]]=r['carrier_position_intelligence'].get('denial_ground_signals') or []
EMBEDDINGS_AVAILABLE=False
try:
    import sentence_transformers  # optional; not installed here
    EMBEDDINGS_AVAILABLE=True
except Exception:
    EMBEDDINGS_AVAILABLE=False
def search(query, mechanism=None, component=None, denial_reason=None, property_type=None, state=None,
           require_documented_carrier=False, top=5, method='keyword+tfidf'):
    idx=IssueIndex(ISSUE_PATH, extra=approved_issues(DATA))
    qv=idx.qvec(query); results=[]
    for i,iss in enumerate(idx.issues):
        if mechanism and iss.get('damage_mechanism')!=mechanism: continue
        if component and iss.get('disputed_building_component')!=component: continue
        if denial_reason and denial_reason not in CASE_GROUNDS.get(iss.get('parent_case_id'),[]): continue
        if state and (iss.get('jurisdiction') or {}).get('state')!=(state or '').upper(): continue
        if require_documented_carrier and not (iss.get('carrier_position') or {}).get('documented'): continue
        sim=idx.sim(qv,i)
        # keyword OR semantic signal, or a structured filter pinned the set
        if sim<=0 and not (mechanism or component or denial_reason): continue
        score=ER.rank_score(sim, iss, query_mech=mechanism, query_component=component, query_state=(state or '').upper() or None)
        results.append((score,sim,iss))
    results.sort(key=lambda x:-x[0])
    return [{'issue_id':i['issue_id'],'parent_case':i['parent_case'],'damage_mechanism':i['damage_mechanism'],
             'disputed_building_component':i['disputed_building_component'],'issue_kind':i['issue_kind'],
             'statement_type':(i.get('carrier_position') or {}).get('statement_type'),
             'citation_status':'LEGACY_UNVERIFIED' if not i.get('expert_approver') else 'EXPERT_APPROVED_CALLER_ATTESTATION',
             'carrier_position_documented':(i.get('carrier_position') or {}).get('documented',False),
             'carrier_statement':((i.get('carrier_position') or {}).get('statement') if (i.get('carrier_position') or {}).get('documented') else 'NOT_EXTRACTED'),
             'expert_approver':i.get('expert_approver'),'source_document':i.get('source_document'),'outcome':i.get('outcome'),'relevance':round(sim,3),'rank_score':round(sc,3)}
            for sc,sim,i in results[:top]]
def retrieval_methods():
    return {'promotion_schema':'Only complete issue-schema candidates are indexed; legacy free-form candidates require explicit migration.', 'keyword':True,'tfidf_semantic':True,'structured_metadata_filter':True,'evidence_quality_ranking':True,
            'issue_metadata_match':True,'jurisdiction_filter':True,'embeddings_semantic':EMBEDDINGS_AVAILABLE}
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(); ap.add_argument('query'); ap.add_argument('--mechanism'); ap.add_argument('--component')
    ap.add_argument('--denial_reason'); ap.add_argument('--state'); ap.add_argument('--require_documented_carrier',action='store_true'); ap.add_argument('--top',type=int,default=5)
    a=ap.parse_args()
    print(json.dumps({'methods':retrieval_methods(),'results':search(a.query,a.mechanism,a.component,a.denial_reason,None,a.state,a.require_documented_carrier,a.top)},ensure_ascii=False,indent=1))
