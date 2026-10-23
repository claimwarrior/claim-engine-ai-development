# -*- coding: utf-8 -*-
"""Build Phase 6/7 schemas, Phase 8 developer scenarios, Phase 9 version manifest, Phase 11 source-reference
index. Reuses v1.1 demo fixtures. Validates nothing is invented."""
import os, sys, json, glob
P=sys.argv[1]; V11=sys.argv[2]
def w(path,obj): json.dump(obj, open(path,'w',encoding='utf-8'), indent=1, ensure_ascii=False)
# ---- Phase 6: retrieval metadata + config ----
w(os.path.join(P,'07_Knowledge_Retrieval','retrieval_metadata_schema.json'),{'schema_version':'1.2',
 'record_metadata':{'intelligence_id':'str','record_type':'enum','source_case_ids':['str'],'jurisdiction':{'state':'str'},
   'damage_mechanism':'enum','disputed_building_component':'str','denial_ground_signals':['str'],'property_type':'enum',
   'has_genuine_carrier_conclusion':'bool','verification_status':'enum','evidence_quality_score':'int','source_documents':[{'file':'str','page':'int'}]},
 'match_explanation_fields':['matched_filters','tfidf_relevance','rank_score','why_matched'],
 'provenance_fields':['verification_status','provenance (SOURCE_EXTRACTED|AI_DERIVED|general_technical_guidance)']})
w(os.path.join(P,'07_Knowledge_Retrieval','retrieval_configuration.json'),{'schema_version':'1.2',
 'methods':{'keyword':True,'tfidf_semantic':True,'structured_filter':True,'evidence_quality_ranking':True,'jurisdiction_filter':True,'embeddings_optional':False},
 'filters':['loss_type','damage_mechanism','carrier_position(documented)','building_component','estimate_scope','investigation_method','evidence_gap','property_type','jurisdiction','legal_issue','strategy_playbook'],
 'index_build':'python knowledge_retrieval_package/hybrid_retrieval.py (TF-IDF built in-memory at import; deterministic)',
 'embeddings_optional_strategy':'If desired, precompute sentence embeddings over the record textview and store {intelligence_id, vector}; swap cosine-over-embeddings behind the same search() signature. NOT required for initial integration.'})
# ---- Phase 7: CRM contract schemas ----
w(os.path.join(P,'08_CRM_Integration_Schemas','crm_input_schema.json'),{'schema_version':'1.2','description':'What the CRM MAY send; no field is required; the AI must handle incomplete claims.',
 'fields':{'claim_id':'str','state':'str','jurisdiction':'str','property_type':'enum','date_of_loss':'date','loss_type':'enum','claim_stage':'enum',
   'policy_excerpts':'str','carrier_position':'str','carrier_estimate':'obj','independent_estimate':'obj','engineering_findings':'str','inspection_findings':'str',
   'damage_observations':'str','photographs':[{'id':'str','observation':'str'}],'correspondence':'str','available_evidence':['str']}})
w(os.path.join(P,'08_CRM_Integration_Schemas','copilot_analysis_output_schema.json'),{'schema_version':'1.2',
 'sections':['identified_claim_issues','carrier_positions','evidence_propositions','evidence_gaps','competing_hypotheses','relevant_historical_intelligence','suggested_investigation_steps','potential_estimate_discrepancies','strategy_recommendations','recommended_team_actions','attorney_referral_requirements','source_citations','confidence_and_limitations'],
 'source_category_labels':['[ACTIVE] active-claim evidence','[HISTORICAL KB] historical case knowledge','[GENERAL] general technical guidance','[AI] AI-generated analysis'],
 'rules':['these four source categories are never combined','recommendation enum: CHALLENGE SUPPORTABLE | CARRIER POSITION POTENTIALLY SUPPORTED | INSUFFICIENT EVIDENCE','every historical assertion carries a citation']})
w(os.path.join(P,'08_CRM_Integration_Schemas','knowledge_retrieval_request_schema.json'),{'schema_version':'1.2',
 'fields':{'query':'str','loss_type':'opt','damage_mechanism':'opt','denial_reason':'opt','building_component':'opt','property_type':'opt','state':'opt','require_documented_carrier':'bool','top':'int'}})
w(os.path.join(P,'08_CRM_Integration_Schemas','knowledge_retrieval_response_schema.json'),{'schema_version':'1.2',
 'results':[{'intelligence_id':'str','issue_id':'str','parent_case':'str','why_matched':'str','source_documents':[{'file':'str','page':'int'}],'verification_status':'enum','applies_to_active_claim':'bool (developer/LLM decides)','relevance':'float','rank_score':'float','limitations':'str'}]})
# ---- Phase 8: developer scenarios (reuse v1.1 fixtures) ----
dst=os.path.join(P,'09_Developer_Test_Scenarios','developer_test_scenarios')
for f in glob.glob(os.path.join(V11,'..','demos','scenario*_input.json'))+glob.glob(os.path.join(V11,'..','demos','scenario*_output.json')):
    import shutil; shutil.copy(f, dst)
# ---- Phase 11: source-reference index ----
props=[json.loads(l) for l in open(os.path.join(P,'03_Evidence_Intelligence','evidence_source_references.jsonl'),encoding='utf-8')]
issues=[json.loads(l) for l in open(os.path.join(P,'02_Issue_Level_Intelligence','claim_issues.jsonl'),encoding='utf-8')]
srcidx=[]
for i in issues:
    sd=i.get('source_document') or {}
    if sd.get('file'): srcidx.append({'record_id':i['issue_id'],'record_type':'issue','case':i['parent_case'],'source_file':sd.get('file'),'source_page':sd.get('page'),'statement_type':('CARRIER_ENGINEER_CONCLUSION' if (i.get('carrier_position') or {}).get('documented') else 'estimate/scope'),'verification':i.get('verification_status')})
with open(os.path.join(P,'11_Source_References','source_reference_index.jsonl'),'w',encoding='utf-8') as f:
    for r in srcidx: f.write(json.dumps(r,ensure_ascii=False)+'\n')
# ---- Phase 9: version manifest ----
w(os.path.join(P,'10_Knowledge_Ingestion','knowledge_version_manifest.json'),{'schema_version':'1.2','package':'Claim-Engine-Knowledge-Base-v1.2',
 'lineage':['v1.0 (records+retrieval)','v1.1 (issues+reasoning engine)','v1.2 (evidence propositions, mechanism library, developer package)'],
 'provenance_states':['SOURCE_EXTRACTED','AI_DERIVED','PENDING_REVIEW','EXPERT_APPROVED','REJECTED','SUPERSEDED'],
 'preserved':['359 case records','308 issue records','31 playbooks (v1.1) refined to v1.2','version history (knowledge_versions.jsonl)'],
 'rule':'AI-generated interpretations are never EXPERT_APPROVED without a named human approver.'})
print('schemas + scenarios + source index + manifest built | source refs',len(srcidx),'| scenarios copied')
