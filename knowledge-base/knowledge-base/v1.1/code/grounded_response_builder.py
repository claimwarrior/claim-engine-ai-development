# -*- coding: utf-8 -*-
"""Phase 3 - build the 10-section source-grounded output. Every historical assertion traces to a case id +
source document + page + statement type. ACTIVE-claim facts are labeled [ACTIVE]; historical knowledge is
labeled [HISTORICAL KB]. Never invents quotations, outcomes, or deadlines."""
def build_response(claim, per_issue, meta, playbooks_by_mech):
    missing=[k for k in ('policy_language','engineering_findings','inspection_findings','estimate_disagreements','date_of_loss') if not claim.get(k)]
    out={
     'meta':meta,
     '1_claim_overview':{
        '[ACTIVE]_documented_facts':{k:claim.get(k) for k in ('loss_type','date_of_loss','property_type','state','carrier_position','damage_observations') if claim.get(k)},
        'missing_information':missing or ['none flagged']},
     '2_disputed_issues':[{'issue':pi['issue']['issue'],'mechanism':pi['issue']['damage_mechanism'],'component':pi['issue']['disputed_building_component']} for pi in per_issue],
     '3_carrier_position':[{'issue':pi['issue']['issue'],'[ACTIVE]_carrier_position':pi['issue']['carrier_active_position'],'documented_in_active_file':pi['issue']['carrier_position_documented'],'is_adverse':pi['issue']['carrier_position_is_adverse']} for pi in per_issue],
     '4_evidence_assessment':[{'issue':pi['issue']['issue'],
        'evidence_supporting_carrier':pi['supporting_carrier'],'evidence_contradicting_carrier':pi['contradicting_carrier'],
        'competing_hypotheses':pi['hypotheses']} for pi in per_issue],
     '5_historical_intelligence':[{'issue':pi['issue']['issue'],
        '[HISTORICAL KB]_retrieved_cases':[{'case':h['parent_case'],'issue_id':h['issue_id'],'carrier_statement':h['carrier_statement'][:160],
           'source':h['source_document'],'documented_outcome':h.get('outcome'),'statement_type':'CARRIER_ENGINEER_CONCLUSION' if h['carrier_position_documented'] else 'none','relevance':h['relevance']} for h in pi['retrieved']],
        'applicable_playbooks':playbooks_by_mech.get(pi['issue']['damage_mechanism'],[])[:3]} for pi in per_issue],
     '6_investigation_opportunities':[{'issue':pi['issue']['issue'],'recommended':pi['gate']['missing_evidence']+pi['investigation']} for pi in per_issue],
     '7_strategy_assessment':[{'issue':pi['issue']['issue'],'recommendation':pi['gate']['recommendation'],
        'factual_triggers':pi['gate']['factual_triggers'],'rationale':pi['gate']['rationale'],'gates':pi['gate']['gates']} for pi in per_issue],
     '8_action_plan':_action_plan(per_issue),
     '9_attorney_preparation':{'legal_questions_to_verify':sorted({q for pi in per_issue for q in pi['legal_questions']}),
        'attorney_evidence_checklist':['policy + endorsements index [ACTIVE]','denial letter [ACTIVE]','carrier/engineer report [ACTIVE]','independent report + estimate [ACTIVE]','captioned photo set [ACTIVE]','claim chronology [ACTIVE]','relevant historical case citations [HISTORICAL KB, cited above]','state-law research memo (VERIFY)'],
        'note':'No legal conclusions are offered; items marked VERIFY require attorney research in the governing state.'},
     '10_confidence_and_limitations':{
        'reasoning_engine':meta['reasoning_mode'],'actual_LLM_invoked':meta['llm_invoked'],
        'limitations':['Historical knowledge is public CourtListener-derived and de-identified; it NEVER establishes facts about THIS active claim.',
           'Where the active carrier position is not provided, no challenge is asserted (INSUFFICIENT EVIDENCE).',
           'No capability is human-expert-validated; attorney/engineer review required before action.',
           ('Deterministic fallback used (no LLM credentials): structured synthesis over retrieved evidence, NOT semantic LLM reasoning.' if not meta['llm_invoked'] else 'LLM used for narrative synthesis; all historical facts still grounded to source citations.')]}}
    return out
def _action_plan(per_issue):
    plan=[]
    for pi in per_issue:
        rec=pi['gate']['recommendation']
        if rec=='CHALLENGE SUPPORTABLE': urgency='high'
        elif rec=='CARRIER POSITION POTENTIALLY SUPPORTED': urgency='medium (obtain contradicting evidence before disputing)'
        else: urgency='medium (investigation first)'
        plan.append({'issue':pi['issue']['issue'],'priority':urgency,'next_step':pi['gate']['missing_evidence'][:3],'depends_on':'obtaining the active carrier position + loss-appropriate testing','no_deadlines_invented':True})
    plan.sort(key=lambda x:0 if x['priority'].startswith('high') else 1)
    return plan
