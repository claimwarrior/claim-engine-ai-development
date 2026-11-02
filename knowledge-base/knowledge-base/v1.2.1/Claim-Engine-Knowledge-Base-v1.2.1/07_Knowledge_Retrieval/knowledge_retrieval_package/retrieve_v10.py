# -*- coding: utf-8 -*-
"""Claim Engine knowledge-retrieval prototype (local, no paid services, stdlib + numpy only).
Combines: (1) structured metadata filtering (loss_type, denial_ground, material, property_type, state,
min_quality, require_genuine_conclusion), (2) full-text + TF-IDF semantic ranking over a text view of each
intelligence record, (3) source citations + evidence-quality ranking, (4) related-strategy discovery.
Every result separates SOURCE-CONFIRMED evidence from RESEARCHER-DERIVED guidance.

Usage:
  python retrieve.py "long-term seepage denial evidence" --loss_type water_plumbing --ground excluded_cause --top 5
  python retrieve.py "hail vs aging on a roof" --loss_type roof_wind_hail
"""
import os, sys, re, json, math, argparse, collections
from retrieval_data import data_path
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(data_path(HERE,'CLAIM_INTELLIGENCE_RECORDS.jsonl'))
def loadjl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
RECS=loadjl(os.path.join(DATA,'CLAIM_INTELLIGENCE_RECORDS.jsonl'))
PLAYS={p['record_id']:p for p in loadjl(os.path.join(DATA,'CLAIM_STRATEGY_PLAYBOOKS.jsonl'))}
TOK=re.compile(r'[a-z0-9]+')
def textview(r):
    cl=r['claim_loss_intelligence']; cp=r['carrier_position_intelligence']
    parts=[cl.get('loss_type') or '',cl.get('property_type') or '',' '.join(cl.get('reported_damage_tags') or []),
      ' '.join(cl.get('materials') or []),' '.join(cp.get('denial_ground_signals') or []),
      cp.get('documented_rationale') or '',' '.join(r['investigation_intelligence'].get('recommended_investigations') or []),
      ' '.join(r['estimate_intelligence'].get('scope_terms') or [])]
    return ' '.join(parts).lower()
DOCS=[textview(r) for r in RECS]; N=len(DOCS)
DF=collections.Counter()
TOKS=[TOK.findall(d) for d in DOCS]
for t in TOKS:
    for w in set(t): DF[w]+=1
IDF={w:math.log((N+1)/(df+1))+1 for w,df in DF.items()}
def vec(toks):
    tf=collections.Counter(toks); v={w:(c/len(toks))*IDF.get(w,math.log(N+1)+1) for w,c in tf.items()} if toks else {}
    nrm=math.sqrt(sum(x*x for x in v.values())) or 1.0
    return {w:x/nrm for w,x in v.items()}
DVECS=[vec(t) for t in TOKS]
def cos(q,d): return sum(q.get(w,0)*x for w,x in d.items())
def search(query, loss_type=None, ground=None, material=None, property_type=None, state=None, min_quality=0, require_genuine=False, top=5):
    qv=vec(TOK.findall(query.lower()))
    out=[]
    for i,r in enumerate(RECS):
        cl=r['claim_loss_intelligence']; cp=r['carrier_position_intelligence']
        if loss_type and cl.get('loss_type')!=loss_type: continue
        if ground and ground not in (cp.get('denial_ground_signals') or []): continue
        if material and material not in (cl.get('materials') or []): continue
        if property_type and cl.get('property_type')!=property_type: continue
        if state and (r['jurisdiction'].get('state') or '')!=state.upper(): continue
        if r.get('evidence_quality_score',0)<min_quality: continue
        if require_genuine and not cp.get('has_genuine_carrier_conclusion'): continue
        sim=cos(qv,DVECS[i])
        score=sim + 0.03*r.get('evidence_quality_score',0)   # evidence-quality boost
        if sim>0 or loss_type or ground: out.append((score,sim,r))
    out.sort(key=lambda x:-x[0])
    return out[:top]
def present(r, sim):
    cp=r['carrier_position_intelligence']; kc=r['knowledge_categories']
    return {
     'intelligence_id':r['intelligence_id'],'source_case':r['source_case_ids'][0],'relevance':round(sim,3),
     'evidence_quality':r.get('evidence_quality_score'),'loss_type':r['claim_loss_intelligence']['loss_type'],
     'jurisdiction_state':r['jurisdiction'].get('state'),'recommendation_tier':r.get('recommendation_tier'),
     'SOURCE_CONFIRMED__carrier_conclusion':(cp['documented_rationale'] if cp['has_genuine_carrier_conclusion'] else 'NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)'),
     'SOURCE_CONFIRMED__citations':r.get('source_documents') or [],
     'SOURCE_CONFIRMED__scope_terms':r['estimate_intelligence'].get('scope_terms') or [],
     'DOCUMENTED_OUTCOME':r['litigation_strategy_intelligence'].get('documented_outcome'),
     'RESEARCHER_DERIVED__investigation':r['investigation_intelligence'].get('recommended_investigations') or [],
     'mapped_playbooks':r.get('mapped_playbooks') or [],'related_intelligence_ids':r.get('related_intelligence_ids') or []}
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('query'); ap.add_argument('--loss_type'); ap.add_argument('--ground'); ap.add_argument('--material')
    ap.add_argument('--property_type'); ap.add_argument('--state'); ap.add_argument('--min_quality',type=int,default=0)
    ap.add_argument('--require_genuine',action='store_true'); ap.add_argument('--top',type=int,default=5)
    a=ap.parse_args()
    res=search(a.query,a.loss_type,a.ground,a.material,a.property_type,a.state,a.min_quality,a.require_genuine,a.top)
    print(json.dumps({'query':a.query,'filters':{k:v for k,v in vars(a).items() if k!='query' and v},
      'n_results':len(res),'results':[present(r,sim) for _,sim,r in res]},ensure_ascii=False,indent=1))
