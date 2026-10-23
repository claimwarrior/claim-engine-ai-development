# -*- coding: utf-8 -*-
"""Phase 5 - 9 provider-neutral AI reasoning modules for the CRM developer. Each module gets a
system prompt + instruction template + input fields + retrieval filters + output JSON schema + decision
rules/safeguards + citation requirements + example in/out + limitations. No live LLM is called here; these
are the instructions the developer wires to their own LLM."""
import os, sys, json
OUT=sys.argv[1]
PROMPTS=os.path.join(OUT,'ai_reasoning_prompts'); INS=os.path.join(OUT,'ai_module_input_schemas'); OUTS=os.path.join(OUT,'ai_module_output_schemas')
SAFE=['Never assert a carrier conclusion that is actually policy wording, a plaintiff allegation, a deposition question, or an owner observation.',
 'Do not assume the carrier is wrong; conclude the carrier may be correct when the evidence supports it.',
 'Label every item [ACTIVE] (this claim) or [HISTORICAL KB] (cited public case).',
 'Cite source (case id + document + page) for every historical assertion; never invent citations, quotations, outcomes, or deadlines.',
 'If the evidence is insufficient, say INSUFFICIENT EVIDENCE and recommend investigation.']
CITE='Every [HISTORICAL KB] statement MUST include {case_id, source_document, page, statement_type}. If a citation cannot be produced, omit the statement.'
M=[
 (1,'claim_issue_identification','Identify the distinct disputed ISSUES in the claim documents.',
  'Read the active-claim text and list each distinct disputed issue (one per damage mechanism / building component / scope dispute). Do not merge unrelated issues; do not invent an issue the documents do not raise.',
  ['loss_type','carrier_position','damage_observations','inspection_findings','engineering_findings','estimate_disagreements'],
  ['loss_type'],
  {'issues':[{'issue':'str','damage_mechanism':'enum','disputed_building_component':'str','basis_in_documents':'str'}]},
  ['Create an issue only where the documents raise it.']),
 (2,'carrier_position_analysis','Extract the carrier POSITION and distinguish it from allegations, policy language, and third-party opinions.',
  'From the active-claim documents, extract ONLY the carrier/engineer documented position on each issue. Classify each candidate statement: carrier_conclusion | policy_wording | plaintiff_allegation | deposition | third_party | owner_observation. Keep only carrier_conclusion as the carrier position; otherwise return NOT_DOCUMENTED.',
  ['carrier_denial_or_report_text','policy_excerpts'],['loss_type'],
  {'carrier_position_by_issue':[{'issue':'str','carrier_position':'str|NOT_DOCUMENTED','statement_type':'enum','source':{'document':'str','page':'int'}}]},
  ['A denial letter paraphrase in a complaint is INDIRECT - mark attribution limitations.']),
 (3,'evidence_analysis','Evaluate whether specific evidence supports, contradicts, or is unrelated to a proposition.',
  'For each proposition (disputed factual question), classify each evidence item: SUPPORTS_CARRIER | CONTRADICTS_CARRIER | SUPPORTS_POLICYHOLDER | SUPPORTS_ALTERNATIVE_HYPOTHESIS | INCONCLUSIVE | UNRELATED | UNVERIFIABLE. Tie each classification to the specific passage and the position being related. Never classify a whole document.',
  ['propositions','active_claim_evidence'],['damage_mechanism'],
  {'evidence_assessments':[{'proposition':'str','evidence_item':'str','classification':'enum','passage':'str','rationale':'str'}]},
  ['A classification must reference a specific passage and position.']),
 (4,'competing_causation_analysis','Evaluate multiple damage mechanisms without prematurely selecting one.',
  'For the issue, list the competing explanations (from the damage-mechanism library). For each: supporting evidence, contradictory evidence, missing evidence, verification methods, uncertainty. Do NOT select the policyholder-favorable explanation by default; identify what evidence would decide.',
  ['damage_mechanism','active_claim_evidence'],['damage_mechanism'],
  {'competing_hypotheses':[{'explanation':'str','supporting':['str'],'contradictory':['str'],'missing':['str'],'verification':['str'],'uncertainty':'enum'}],'decider':'what evidence would resolve it'},
  ['No premature selection; report uncertainty honestly.']),
 (5,'historical_knowledge_application','Retrieve relevant historical intelligence and judge whether it applies.',
  'Query the knowledge base for issues/cases/playbooks matching the active issue (mechanism, denial reason, component, state). For each retrieved item, state WHY it matched and whether it applies to THIS claim (same mechanism and dispute) or not. Historical knowledge never establishes active-claim facts.',
  ['active_issue','retrieval_filters'],['loss_type','damage_mechanism','denial_reason','state'],
  {'retrieved':[{'case_id':'str','issue_id':'str','why_matched':'str','applies_to_active_claim':'bool','source':{'document':'str','page':'int'},'documented_outcome':'str'}]},
  ['Mark non-applicable matches explicitly; do not transfer historical facts to the active claim.']),
 (6,'investigation_recommendations','Identify evidence gaps and propose technically appropriate investigations.',
  'Given the issue, carrier position, and available evidence, list the missing evidence and the loss-appropriate investigation steps (from the mechanism library) that would resolve the dispute. Do not recommend roof tests for a water loss, etc.',
  ['issue','carrier_position','available_evidence'],['damage_mechanism'],
  {'evidence_gaps':['str'],'recommended_investigations':[{'step':'str','establishes':'str','appropriate_when':'str'}]},
  ['Investigations must be loss-appropriate and tied to the disputed question.']),
 (7,'ai_vs_carrier','Compare carrier findings/estimate against independent findings/scope/measurements.',
  'Compare the carrier estimate/findings to the independent estimate/findings line by line. Identify scope differences, quantity/measurement disputes, repair-vs-replace, and code items. Flag each as supported, disputed, or unresolved with the evidence needed.',
  ['carrier_estimate','independent_estimate','measurements','findings'],['damage_mechanism'],
  {'comparison':[{'line_item':'str','carrier':'str','independent':'str','status':'enum','evidence_needed':'str'}]},
  ['Do not assume the independent estimate is correct; identify what would resolve each difference.']),
 (8,'claim_strategy','Generate an evidence-grounded strategy per issue without favoring the policyholder.',
  'For each issue apply the evidence gate: CHALLENGE SUPPORTABLE only if a documented carrier position is contradicted by identified evidence; CARRIER POSITION POTENTIALLY SUPPORTED if evidence favors the carrier or the challenge is weakened; INSUFFICIENT EVIDENCE otherwise. Provide the factual triggers and the rationale.',
  ['issues','evidence_assessments','carrier_positions'],['damage_mechanism'],
  {'strategy_by_issue':[{'issue':'str','recommendation':'enum','factual_triggers':['str'],'missing_evidence':['str'],'rationale':'str'}]},
  ['Never default to challenge; require a documented carrier position + contradicting evidence for CHALLENGE.']),
 (9,'attorney_referral_preparation','Organize factual disputes, evidence, expert findings, and unresolved legal questions for attorney review.',
  'Assemble an attorney-ready package: factual disputes per issue, the evidence for/against each side, expert findings, and the unresolved legal questions (state-law VERIFY items). Offer NO legal conclusions. Separate [ACTIVE] documents from [HISTORICAL KB] citations.',
  ['issues','evidence_assessments','jurisdiction'],['state','legal_issue'],
  {'attorney_package':{'factual_disputes':['str'],'evidence_for':['str'],'evidence_against':['str'],'expert_findings':['str'],'unresolved_legal_questions_VERIFY':['str'],'exhibit_checklist':['str']}},
  ['No legal conclusions; all legal questions are VERIFY items for the attorney.']),
]
workflows={'schema_version':'1.2','pipeline_order':[m[1] for m in M],'provider_neutral':True,'note':'Wire each module to your own LLM; outputs chain (issues -> carrier position -> evidence -> hypotheses -> historical -> investigation -> ai_vs_carrier -> strategy -> attorney).'}
for n,name,purpose,instr,infields,filters,outschema,rules in M:
    md=['# Module %d - %s'%(n,name.replace('_',' ').title()),'',
     '## Purpose','%s'%purpose,'',
     '## Developer-ready SYSTEM PROMPT (provider-neutral)',
     '```','You are a property-insurance claims-analysis assistant used inside the Claim Engine CRM. %s'%purpose,
     'Operate ONLY on the structured input provided plus retrieved [HISTORICAL KB] records. '+ ' '.join(SAFE),
     CITE,
     'Return ONLY valid JSON matching the provided output schema.','```','',
     '## Task instruction template','%s'%instr,'',
     '## Required input fields','- '+'\n- '.join(infields),'',
     '## Required knowledge-retrieval filters','- '+'\n- '.join(filters),'',
     '## Decision rules & safeguards','- '+'\n- '.join(SAFE+rules),'',
     '## Source-citation requirements',CITE,'',
     '## Example input','```json','%s'%json.dumps({k:'<%s>'%k for k in infields}),'```','',
     '## Example output','```json','%s'%json.dumps(outschema,indent=1),'```','',
     '## Known limitations','- Automated attribution is heuristic, not expert-verified.','- Historical knowledge never establishes active-claim facts.','- No live LLM has been validated on this module; the developer must integrate and test.']
    open(os.path.join(PROMPTS,'MODULE_%d_%s.md'%(n,name)),'w',encoding='utf-8').write('\n'.join(md))
    json.dump({'module':name,'input_fields':infields,'retrieval_filters':filters}, open(os.path.join(INS,'MODULE_%d_%s.json'%(n,name)),'w',encoding='utf-8'), indent=1)
    json.dump({'module':name,'output_schema':outschema}, open(os.path.join(OUTS,'MODULE_%d_%s.json'%(n,name)),'w',encoding='utf-8'), indent=1)
json.dump(workflows, open(os.path.join(OUT,'ai_reasoning_workflows.json'),'w',encoding='utf-8'), indent=1)
print('AI MODULES written:',len(M),'| prompts, input schemas, output schemas, workflows')
