# -*- coding: utf-8 -*-
"""Phase 7 - Claim Engine Copilot API contract (library form; no server/CRM built). Structured JSON in/out.
Eight operations. Historical public-case knowledge and confidential active-claim data stay logically
separated; every response declares `tenant_isolation` and keeps `[HISTORICAL KB]` vs `[ACTIVE]` labels.
A real deployment wraps dispatch() behind auth + per-claim authorization (not implemented here)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claim_reasoning_engine import analyze_claim
import hybrid_retrieval as HR, competing_hypotheses as CH, claim_issue_analyzer as CIA
DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
PLAYBOOKS=[json.loads(l) for l in open(os.path.join(DATA,'claim_strategy_playbooks.jsonl'),encoding='utf-8')]
def _iso(resp): resp['tenant_isolation']='historical KB is public/de-identified; active-claim data is caller-scoped and never shared across tenants'; return resp
def analyze_claim_op(req): return _iso({'operation':'analyze_claim','result':analyze_claim(req.get('active_claim',{}))})
def analyze_issue_op(req):
    claim=req.get('active_claim',{}); issues=CIA.identify_issues(claim)
    target=req.get('issue_mechanism')
    if not target:
        return _iso({'operation':'analyze_issue','error':'issue_mechanism is required'})
    sel=[i for i in issues if i['damage_mechanism']==target]
    full=analyze_claim(claim, issue_mechanism=target)
    return _iso({'operation':'analyze_issue','issues':sel,'strategy':full['7_strategy_assessment'],
                 'competing_hypotheses':CH.hypotheses(target) if sel else []})
def retrieve_cases_op(req):
    return _iso({'operation':'retrieve_relevant_cases','results':HR.search(req.get('query',''),mechanism=req.get('mechanism'),component=req.get('component'),denial_reason=req.get('denial_reason'),state=req.get('state'),require_documented_carrier=req.get('require_documented_carrier',False),top=req.get('top',5))})
def retrieve_playbooks_op(req):
    m=req.get('mechanism'); out=[p for p in PLAYBOOKS if (not m) or m in p.get('applicable_mechanisms',[])]
    return _iso({'operation':'retrieve_strategy_playbooks','count':len(out),'playbooks':[{'playbook_id':p['playbook_id'],'title':p['title'],'knowledge_category':p['knowledge_category'],'when_carrier_may_be_supported':p['when_carrier_position_may_be_supported'],'when_challenge_supportable':p['when_challenge_may_be_supportable'],'historical_source_references':p['historical_source_references']} for p in out]})
def evidence_gaps_op(req):
    full=analyze_claim(req.get('active_claim',{}))
    return _iso({'operation':'identify_evidence_gaps','gaps':[{'issue':g['issue'],'recommended':g['recommended']} for g in full['6_investigation_opportunities']]})
def investigation_op(req):
    full=analyze_claim(req.get('active_claim',{}))
    return _iso({'operation':'generate_investigation_recommendations','by_issue':[{'issue':g['issue'],'investigation':g['recommended']} for g in full['6_investigation_opportunities']]})
def attorney_prep_op(req):
    full=analyze_claim(req.get('active_claim',{}))
    return _iso({'operation':'generate_attorney_referral_prep','attorney_preparation':full['9_attorney_preparation']})
def explain_sources_op(req):
    full=analyze_claim(req.get('active_claim',{}))
    srcs=[]
    for hi in full['5_historical_intelligence']:
        for c in hi['[HISTORICAL KB]_retrieved_cases']:
            srcs.append({'case':c['case'],'issue_id':c['issue_id'],'source':c['source'],'statement_type':c['statement_type'],'verification':'SOURCE_EXTRACTED (automated attribution; not human-verified)'})
    return _iso({'operation':'explain_sources','sources':srcs,'note':'Every historical assertion traces to a case id + source document; none establishes facts about the active claim.'})
OPS={'analyze_claim':analyze_claim_op,'analyze_issue':analyze_issue_op,'retrieve_relevant_cases':retrieve_cases_op,
 'retrieve_strategy_playbooks':retrieve_playbooks_op,'identify_evidence_gaps':evidence_gaps_op,
 'generate_investigation_recommendations':investigation_op,'generate_attorney_referral_prep':attorney_prep_op,'explain_sources':explain_sources_op}
def dispatch(request):
    op=request.get('operation')
    if op not in OPS: return {'error':'unknown operation','available':sorted(OPS)}
    return OPS[op](request)
if __name__=='__main__':
    req=json.load(open(sys.argv[1],encoding='utf-8')) if len(sys.argv)>1 else {'operation':'retrieve_strategy_playbooks','mechanism':'water_plumbing'}
    out=dispatch(req)
    open('_api_out.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=1))
    print('operation:',req.get('operation'),'| ok | wrote _api_out.json')
