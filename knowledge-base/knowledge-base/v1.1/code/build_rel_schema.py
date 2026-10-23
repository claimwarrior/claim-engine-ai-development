# -*- coding: utf-8 -*-
"""Demo the Phase-8 controlled loop; build knowledge_relationships.jsonl + reasoning/API schemas."""
import os, sys, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
D=os.path.join(HERE,'..','data')
import knowledge_ingestion as KI, knowledge_promotion as KP, knowledge_versioning as KV
# Phase-8 controlled-loop demonstration
gap=KI.detect_gap('EPDM commercial flat roof ponding vs hail', mechanism='roof_wind_hail')
rid=KI.ingest_candidate(D, {'claim_problem':'EPDM ponding vs hail on a flat commercial roof','note':'candidate from new evidence'},
                        [{'file':'new_engineer_report.pdf','page':4}], derivation='AI_DERIVED', actor='copilot')
KP.promote(D, rid, approver='reviewer:J.Adjuster-PA')
print('PIPELINE DEMO | gap_detected:',gap['is_gap'],'| candidate:',rid,'| final_state:',KV.current_state(D,rid))
# knowledge_relationships.jsonl
pbs=[json.loads(l) for l in open(os.path.join(D,'claim_strategy_playbooks.jsonl'),encoding='utf-8')]
rels=[]
for p in pbs:
    m=p['applicable_mechanisms'][0]
    rels.append({'relationship_type':'denial_mechanism_investigation_playbook','mechanism':m,'playbook_id':p['playbook_id'],
      'investigation_methods':p['investigation_methods'],'evidence_requirements':p['relevant_evidence'],
      'competing_explanations':p['competing_explanations'],'coverage_questions':p['potential_coverage_questions'],
      'historical_source_references':p['historical_source_references']})
with open(os.path.join(D,'knowledge_relationships.jsonl'),'w',encoding='utf-8') as f:
    for r in rels: f.write(json.dumps(r,ensure_ascii=False)+'\n')
# schemas
json.dump({'schema_version':'1.1','sections':['1_claim_overview','2_disputed_issues','3_carrier_position','4_evidence_assessment','5_historical_intelligence','6_investigation_opportunities','7_strategy_assessment','8_action_plan','9_attorney_preparation','10_confidence_and_limitations'],'labels':{'[ACTIVE]':'facts from the active claim','[HISTORICAL KB]':'public CourtListener-derived knowledge with case id + source citation'},'recommendation_values':['CHALLENGE SUPPORTABLE','CARRIER POSITION POTENTIALLY SUPPORTED','INSUFFICIENT EVIDENCE'],'rules':['historical facts never establish active-claim facts','no invented quotations/outcomes/deadlines','actual_LLM_invoked reported per run']}, open(os.path.join(D,'reasoning_output_schema.json'),'w',encoding='utf-8'), indent=1)
json.dump({'schema_version':'1.1','operations':{'analyze_claim':{'request':{'operation':'analyze_claim','active_claim':'{...}'},'response':'10-section grounded analysis'},'analyze_issue':{'request':{'operation':'analyze_issue','active_claim':'{...}','issue_mechanism':'roof_wind_hail'}},'retrieve_relevant_cases':{'request':{'operation':'retrieve_relevant_cases','query':'str','mechanism':'opt','denial_reason':'opt','state':'opt'}},'retrieve_strategy_playbooks':{'request':{'operation':'retrieve_strategy_playbooks','mechanism':'opt'}},'identify_evidence_gaps':{},'generate_investigation_recommendations':{},'generate_attorney_referral_prep':{},'explain_sources':{}},'tenant_isolation':'historical KB public/de-identified; active-claim data caller-scoped; no cross-tenant sharing','auth':'caller wraps dispatch() behind auth + per-claim authorization (not implemented in this phase)'}, open(os.path.join(D,'copilot_api_schema.json'),'w',encoding='utf-8'), indent=1)
print('relationships',len(rels),'| schemas written')
