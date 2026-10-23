# -*- coding: utf-8 -*-
"""Phase 3 - orchestrator. Runs the full pipeline on an ACTIVE claim:
 input -> facts -> issue identification -> carrier-position analysis -> historical retrieval ->
 evidence comparison -> competing hypotheses -> evidence-gated strategy -> investigation -> action plan.
Every stage is implemented. Uses the LLM adapter for optional narrative synthesis; a deterministic fallback
produces the structured result when no LLM is available (and says so). Historical facts are grounded to
source citations; active-claim facts are kept separate."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claim_issue_analyzer as CIA, evidence_gate as EG, competing_hypotheses as CH, hybrid_retrieval as HR, grounded_response_builder as GRB
from llm_adapter import get_adapter
DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
PLAYBOOKS=[json.loads(l) for l in open(os.path.join(DATA,'claim_strategy_playbooks.jsonl'),encoding='utf-8')] if os.path.exists(os.path.join(DATA,'claim_strategy_playbooks.jsonl')) else []
PB_BY_MECH={}
for p in PLAYBOOKS:
    for m in (p.get('applicable_mechanisms') or [p.get('loss_category')]):
        PB_BY_MECH.setdefault(m,[]).append(p.get('playbook_id') or p.get('record_id'))
def analyze_claim(claim, issue_mechanism=None):
    adapter=get_adapter()
    issues=CIA.identify_issues(claim)
    if issue_mechanism is not None:
        issues=[i for i in issues if i['damage_mechanism']==issue_mechanism]
    per_issue=[]
    for iss in issues:
        mech=iss['damage_mechanism']
        # historical retrieval for this issue
        retr=HR.search(' '.join([iss['issue'],iss['carrier_active_position'],mech]), mechanism=mech,
                       state=(claim.get('state') or None), require_documented_carrier=False, top=4)
        # evidence comparison: the ACTIVE claim's contradicting evidence (what the user supplied)
        active_contra=[e for e in (claim.get('available_evidence') or []) if e]
        contradicting = active_contra if (iss['carrier_position_is_adverse'] and active_contra) else []
        hyps=CH.hypotheses(mech)
        # loss-appropriate investigation = union of hypotheses' verification methods
        inv=sorted({m for h in hyps for m in h['verification_methods']})
        gate=EG.evaluate(iss['carrier_position_documented'], iss['carrier_active_position'], bool(mech),
                         contradicting_evidence=contradicting, missing_evidence=[m for h in hyps for m in h['missing_evidence']][:6],
                         active_claim_evidence=active_contra, issue_mechanism=mech,
                         carrier_source=claim.get('carrier_source'),
                         conflict_review=(claim.get('evidence_reviews') or {}).get(mech),
                         source_rationale=(claim.get('source_rationales') or {}).get(mech),
                         supporting_evidence=claim.get('supporting_evidence'))
        legalq=['Governing %s law on %s (VERIFY)'%(claim.get('state') or '?', mech.replace('_',' ')),'Concurrent-causation / anti-concurrent-cause rule (state-specific)']
        per_issue.append({'issue':iss,'retrieved':retr,'hypotheses':hyps,'investigation':inv,'gate':gate,
          'supporting_carrier':gate['accepted_support'] or ['NONE VERIFIED; a carrier assertion alone is not independent supporting evidence'],
          'contradicting_carrier':(gate['accepted_contradictions'] or ['NONE VERIFIED for this issue - obtain loss-appropriate cited evidence (see investigation)']),
          'legal_questions':legalq})
    meta={'reasoning_mode':('LLM-assisted (%s)'%adapter.provider if adapter.available else 'deterministic_fallback (structured synthesis; no LLM)'),
          'llm_invoked':False,'llm_provider':adapter.provider,'retrieval_methods':HR.retrieval_methods()}
    resp=GRB.build_response(claim, per_issue, meta, PB_BY_MECH)
    # optional LLM narrative overlay (kept separate; does not alter the grounded structure)
    if adapter.available:
        sysmsg='You are a property-insurance claims analyst. Summarize ONLY from the structured analysis provided. Never invent cases, quotations, outcomes, or deadlines. Keep active-claim facts separate from historical knowledge.'
        txt,used=adapter.complete(sysmsg, json.dumps(resp)[:12000], max_tokens=800)
        if used: resp['llm_narrative_summary']=txt; resp['meta']['llm_invoked']=True
    return resp
if __name__=='__main__':
    claim=json.load(open(sys.argv[1],encoding='utf-8')) if len(sys.argv)>1 else {'loss_type':'roof_wind_hail','state':'TX','carrier_position':'Damage attributed to wear and tear, not hail','damage_observations':'bruising and mat fracture on north slope','estimate_disagreements':'scope below RCV','available_evidence':[]}
    print(json.dumps(analyze_claim(claim),ensure_ascii=False,indent=1))
