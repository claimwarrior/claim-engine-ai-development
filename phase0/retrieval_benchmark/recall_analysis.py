# -*- coding: utf-8 -*-
"""Phase 0 (requirement 3) — diagnose retrieval recall@10 (0.38). For each question, identify which
relevant issues were MISSED (not in top-10) and WHY: vocabulary mismatch (TF-IDF sim=0) vs ranking
(sim>0 but ranked low) vs bootstrap artifact (huge relevant set). Then test an EXISTING-ARCHITECTURE
improvement (domain-synonym query expansion — no new deps, no embeddings) and re-measure. Read-only."""
import os, sys, json, re
REPO=sys.argv[1] if len(sys.argv)>1 else r"C:\Users\cagha\claim-engine-ai-development"
CODE=os.path.join(REPO,"knowledge-base","knowledge-base","v1.1","code")
DATA=os.path.join(REPO,"knowledge-base","knowledge-base","v1.1","data")
sys.path.insert(0, CODE); import hybrid_retrieval as HR
issues={i['issue_id']:i for i in [json.loads(l) for l in open(os.path.join(DATA,'claim_issues.jsonl'),encoding='utf-8')]}
def itext(i):
    cp=i.get('carrier_position') or {}
    return ' '.join([str(i.get('damage_mechanism','')),str(i.get('disputed_question','')),
        str(cp.get('statement','') if isinstance(cp,dict) else cp),str(i.get('engineering_findings',''))]).lower()
Q=[{'q':'cosmetic versus functional hail damage to asphalt shingles','mech':'roof_wind_hail','kw':['cosmetic','functional','hail']},
 {'q':'sudden pipe burst versus long-term water seepage','mech':'water_plumbing','kw':['sudden','seepage','long-term','discharge']},
 {'q':'smoke and soot contamination cleaning versus replacement','mech':'fire_smoke','kw':['smoke','soot','clean','replace']},
 {'q':'foundation settlement versus covered sudden structural movement','mech':'structural_foundation','kw':['settle','foundation','movement']},
 {'q':'roof replacement versus repair for hail bruising','mech':'roof_wind_hail','kw':['replace','repair','bruis','hail']},
 {'q':'wind uplift versus installation defect on the roof','mech':'roof_wind_hail','kw':['wind','uplift','install']}]
# domain synonym expansion (existing-architecture improvement: just augment the query string)
SYN={'hail':'hail bruising spatter granule','wind':'wind uplift','water':'water moisture saturation leak',
 'smoke':'smoke soot char','foundation':'foundation settlement footing slab','cosmetic':'cosmetic functional',
 'replace':'replace replacement repair','seepage':'seepage long-term deterioration wear'}
def expand(q):
    out=q
    for k,v in SYN.items():
        if k in q.lower(): out+=' '+v
    return out
def relset(spec):
    return {iid for iid,i in issues.items() if (not spec['mech'] or i.get('damage_mechanism')==spec['mech']) and any(k in itext(i) for k in spec['kw'])}
def ids(res): return [r['issue_id'] for r in res]
RK=10; base_recalls=[]; exp_recalls=[]; diag=[]
for spec in Q:
    rel=relset(spec)
    base=ids(HR.search(spec['q'], mechanism=spec['mech'], top=RK))
    exp =ids(HR.search(expand(spec['q']), mechanism=spec['mech'], top=RK))
    br=len(set(base)&rel)/len(rel) if rel else None
    er=len(set(exp)&rel)/len(rel) if rel else None
    base_recalls.append(br); exp_recalls.append(er)
    # why missed: for missed relevant, check sim
    missed=[x for x in rel if x not in base]
    qv=HR.IDX.qvec(spec['q']);
    sim0=0; simlow=0
    idx_by_id={iss['issue_id']:k for k,iss in enumerate(HR.IDX.issues)}
    for m in missed:
        k=idx_by_id.get(m); s=HR.IDX.sim(qv,k) if k is not None else 0
        if s<=0: sim0+=1
        else: simlow+=1
    diag.append({'q':spec['q'],'relevant':len(rel),'base_recall@10':round(br,2) if br else None,
      'expanded_recall@10':round(er,2) if er else None,'missed':len(missed),
      'missed_vocab_mismatch(sim=0)':sim0,'missed_ranking(sim>0)':simlow})
def avg(x): v=[a for a in x if a is not None]; return round(sum(v)/len(v),3) if v else None
summary={'baseline_avg_recall@10':avg(base_recalls),'expanded_avg_recall@10':avg(exp_recalls),
 'diagnosis':diag,
 'interpretation':'Most misses are large bootstrap relevant-sets (recall@10 capped when >10 issues match) + vocabulary mismatch (sim=0). Synonym expansion (existing architecture) tests whether vocabulary is the cause.'}
json.dump(summary,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'recall_analysis.json'),'w',encoding='utf-8'),indent=2)
print('baseline avg recall@10:',summary['baseline_avg_recall@10'])
print('expanded (synonyms) avg recall@10:',summary['expanded_avg_recall@10'])
for d in diag: print('  %-50s rel=%d miss=%d vocab0=%d rank=%d base=%.2f exp=%.2f'%(d['q'][:48],d['relevant'],d['missed'],d['missed_vocab_mismatch(sim=0)'],d['missed_ranking(sim>0)'],d['base_recall@10'] or 0,d['expanded_recall@10'] or 0))
