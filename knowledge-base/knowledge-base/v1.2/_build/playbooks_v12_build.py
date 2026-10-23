# -*- coding: utf-8 -*-
"""Phase 4 - refine the 31 playbooks into the v1.2 conditional format (full field set). Playbooks GUIDE
reasoning (what evidence distinguishes causes, what supports each side, what remains unresolved) and do NOT
dictate a conclusion. No padding to inflate counts. Outputs claim_strategy_playbooks_v1_2.jsonl,
playbook_conditions.jsonl, playbook_evidence_requirements.jsonl, playbook_relationships.jsonl."""
import os, sys, json, collections
PB=sys.argv[1]; ISSUES=sys.argv[2]; OUT=sys.argv[3]
pbs=[json.loads(l) for l in open(PB,encoding='utf-8')]
issues=[json.loads(l) for l in open(ISSUES,encoding='utf-8')]
cases_by_mech=collections.defaultdict(set)
for i in issues:
    if (i.get('carrier_position') or {}).get('documented'): cases_by_mech[i['damage_mechanism']].add(i['parent_case'])
v12=[]; conds=[]; evreq=[]; rels=[]
by_cat=collections.defaultdict(list)
for p in pbs:
    m=p['applicable_mechanisms'][0]; refs=sorted(cases_by_mech.get(m,set()))[:8]
    r={'playbook_id':p['playbook_id'],'version':'1.2','loss_type':p['loss_category'],
      'applicable_building_components':[], 'specific_disputed_issue':p['title'],
      'triggering_claim_conditions':p['applicable_claim_conditions'],
      'carrier_arguments_commonly_associated':[p['title']+' denial/limitation'],
      'evidence_supporting_carrier':p['when_carrier_position_may_be_supported'],
      'evidence_that_could_support_a_challenge':p['when_challenge_may_be_supportable'],
      'alternative_explanations':p['competing_explanations'],
      'investigation_requirements':p['investigation_methods'],'technical_testing_options':p['investigation_methods'],
      'evidence_collection_checklist':p['relevant_evidence'],'estimating_considerations':['repair-vs-replace','code-upgrade (Ordinance & Law)','matching where applicable'],
      'policy_questions':p['potential_coverage_questions'],'jurisdictional_limitations':'state-specific - VERIFY (concurrent-causation, appraisal, matching, bad-faith)',
      'appropriate_next_actions':'Gather the distinguishing evidence below; classify per the evidence gate (INSUFFICIENT / CARRIER POTENTIALLY SUPPORTED / CHALLENGE SUPPORTABLE). Do NOT presume a conclusion.',
      'expert_referral_triggers':['competing expert opinions','methodology/admissibility (Daubert) exposure','causation requires licensed-PE opinion'],
      'attorney_referral_triggers':['coverage/exclusion interpretation','appraisal vs coverage pivot','potential bad-faith / claims-handling issue'],
      'historical_case_references':refs,
      'source_and_verification_status':('general_domain_knowledge + historical_case_references; PENDING_EXPERT_REVIEW' if refs else 'general_domain_knowledge; PENDING_EXPERT_REVIEW'),
      'conditional_guidance':'This playbook guides reasoning; it does not instruct a challenge. Apply it only after the distinguishing evidence is evaluated.'}
    v12.append(r); by_cat[p['loss_category']].append(p['playbook_id'])
    conds.append({'playbook_id':p['playbook_id'],'triggering_conditions':p['applicable_claim_conditions'],
      'facts_that_could_support_carrier':p['when_carrier_position_may_be_supported'],
      'facts_that_could_support_policyholder':p['when_challenge_may_be_supportable'],
      'unresolved_questions':p['potential_coverage_questions']})
    evreq.append({'playbook_id':p['playbook_id'],'evidence_required':p['relevant_evidence'],'evidence_gaps':p['evidence_gaps'],
      'distinguishing_evidence':p['relevant_evidence']})
# playbook relationships: same category + shared mechanism
for p in pbs:
    cat=p['loss_category']; rel=[q for q in by_cat[cat] if q!=p['playbook_id']]
    rels.append({'playbook_id':p['playbook_id'],'related_playbooks_same_category':rel,'applicable_mechanisms':p['applicable_mechanisms']})
with open(os.path.join(OUT,'claim_strategy_playbooks_v1_2.jsonl'),'w',encoding='utf-8') as f:
    for r in v12: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'playbook_conditions.jsonl'),'w',encoding='utf-8') as f:
    for r in conds: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'playbook_evidence_requirements.jsonl'),'w',encoding='utf-8') as f:
    for r in evreq: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'playbook_relationships.jsonl'),'w',encoding='utf-8') as f:
    for r in rels: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('PLAYBOOKS v1.2',len(v12),'| by category',{k:len(v) for k,v in by_cat.items()},'| conditions',len(conds),'| relationships',len(rels))
