# -*- coding: utf-8 -*-
"""Build the operational Claim Engine knowledge base from the existing validated artifacts.
Converts the 359 case intelligence + attributed reasoning + outcomes + scope + image tags into:
  CLAIM_INTELLIGENCE_RECORDS.jsonl   (dimensions A-F + 6 separated knowledge categories + required fields)
  CLAIM_INTELLIGENCE_RELATIONSHIPS.jsonl (claim-problem -> causes -> evidence -> investigation -> cases -> strategy -> attorney)
  CLAIM_STRATEGY_PLAYBOOKS.jsonl      (denial_to_action framework enriched with the actual supporting case IDs)
HONEST: a carrier position is recorded ONLY where a genuine attributed carrier/engineer conclusion exists
(else NOT_EXTRACTED). Knowledge is split into source-confirmed / expert-opinion / court-finding /
researcher-derived / general-guidance / unverified-hypothesis categories; they are never merged.
Preserves originals; writes new versioned files. No destructive overwrite of source data."""
import os, sys, json, csv, collections
AUTO=sys.argv[1]; V5=sys.argv[2]; AUD=sys.argv[3]; OUT=sys.argv[4]
def loadjl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
intel={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_intelligence_records.jsonl'))}
reason={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_reasoning_records_auto.jsonl'))}
outs={r['folder']:r for r in loadjl(os.path.join(AUTO,'case_outcomes.jsonl'))}
expert={r['folder']:r for r in loadjl(os.path.join(AUTO,'expert_narrative_records.jsonl'))}
plays=loadjl(os.path.join(V5,'denial_to_action_framework.jsonl'))
def state_of(court):
    c=(court or '').strip()
    return c[:2].upper() if len(c)>=2 and c[:2].isalpha() else ''
def oc(r): return (r.get('outcome_refined') or r.get('outcome')) if r else None
DOCUMENTED={'PLAINTIFF_JUDGMENT','DEFENDANT_JUDGMENT','SETTLED_OR_DISMISSED_W_PREJUDICE','SETTLED_CONSENT_JUDGMENT','DEFENDANT_SJ'}
recs=[]; rels=[]
for folder,it in intel.items():
    cid=folder.split('_')[0]; rr=reason.get(folder,{}); o=outs.get(folder); ex=expert.get(folder)
    cat=it.get('category'); genuine=rr.get('has_genuine_carrier_conclusion',False)
    concl=[c for c in rr.get('carrier_engineer_conclusions',[])]
    grounds=it.get('denial_grounds') or []
    dmg=list((it.get('damage_profile') or {}).keys()); mat=list((it.get('material_profile') or {}).keys())
    inv=it.get('recommended_investigation') or []
    outcome=oc(o); outcome_documented=outcome in DOCUMENTED
    # ---- 6 separated knowledge categories (never merged) ----
    kc={'source_confirmed_facts':[], 'expert_opinions':[], 'court_findings':[], 'researcher_derived_lessons':[], 'general_technical_guidance':[], 'unverified_hypotheses':[]}
    if genuine:
        for c in concl[:4]:
            kc['expert_opinions'].append({'statement':c['statement'],'speaker':c.get('speaker'),'source_file':c.get('file'),'source_page':c.get('page'),'attribution':'DIRECT (attributed carrier/engineer conclusion)'})
    if it.get('scope_terms'):
        kc['source_confirmed_facts'].append({'fact':'Estimate scope line-items present in the filed record','scope_terms':it['scope_terms'][:25],'source':'filed estimate exhibit'})
    if outcome_documented:
        kc['source_confirmed_facts'].append({'fact':'Documented disposition','value':outcome,'source':'court docket terminating entry'})
    for g in grounds:
        kc['researcher_derived_lessons'].append({'denial_ground':g,'loss_appropriate_investigation':[s for s in inv][:8],'basis':'loss-type x denial-ground framework (researcher-derived, not case-specific proof)'})
    kc['general_technical_guidance'].append({'guidance':'Standards for %s disputes'%(cat or 'property'),'refs':['HAAG functional-damage (roof hail)','ASTM D3161/D7158 (wind)','ASCE 7 (wind zones)','NFPA 921 (fire origin & cause)','IICRC S500 (water)'],'scope':'national technical guidance, not legal advice'})
    if ex:
        kc['researcher_derived_lessons'].append({'bespoke_expert_lesson':ex.get('transferable_lesson'),'should_avoid':ex.get('claim_engine_should_avoid'),'basis':'human-synthesized from this case, attorney/expert review required'})
    if not genuine:
        kc['unverified_hypotheses'].append({'note':'No genuine carrier/engineer conclusion in the filed exhibit; denial grounds below are keyword signals, not a proven carrier position','denial_ground_signals':grounds})
    rec={
     'intelligence_id':'CE-INTEL-%s'%cid.upper(),'record_type':'case_intelligence','schema_version':'1.0',
     'source_case_ids':[folder],
     'jurisdiction':{'court':it.get('court') or state_of((o or {}).get('court')),'state':state_of((o or {}).get('court')),'binding_status':'VERIFY - federal district docket; NOT binding statewide authority'},
     'claim_loss_intelligence':{'loss_type':cat,'property_type':it.get('property_type'),'building_components_inferred':mat,'reported_damage_tags':dmg,'materials':mat,'competing_explanations_detected':grounds,'attribution_note':'damage/material tags are context-derived (page text), NOT visually validated'},
     'carrier_position_intelligence':{'has_genuine_carrier_conclusion':genuine,'documented_rationale':(concl[0]['statement'] if genuine and concl else 'NOT_EXTRACTED'),'carrier_findings':[{'statement':c['statement'],'source_file':c.get('file'),'source_page':c.get('page')} for c in concl[:4]] if genuine else [],'denial_ground_signals':grounds,'attribution':'DIRECT_SOURCE_CONFIRMED' if genuine else 'NOT_EXTRACTED','source_limitations':'keyword-detected grounds are not a proven carrier position; verify against the actual denial letter' if not genuine else 'attributed via automated classifier, not human-verified'},
     'investigation_intelligence':{'recommended_investigations':inv,'evidence_missing_or_to_obtain':it.get('evidence_gaps_to_fill') or inv,'when_appropriate':'applies when the matching denial ground(s) are asserted for a %s loss'%cat},
     'estimate_intelligence':{'scope_terms':it.get('scope_terms') or [],'repair_vs_replace_signal':it.get('repair_vs_replace_signal',False),'note':'single-exhibit harvest; carrier-vs-independent estimate pairing NOT available'},
     'litigation_strategy_intelligence':{'documented_outcome':outcome if outcome_documented else ('PENDING/UNRESOLVED' if outcome else 'not harvested'),'outcome_source':'documented terminating docket entry' if outcome_documented else 'docket status','expert_challenge':it.get('expert_challenge',False),'transferable_lessons':(kc['researcher_derived_lessons'][:2])},
     'attorney_prep_intelligence':{'evidence_an_attorney_needs':it.get('evidence_gaps_to_fill') or inv,'legal_questions_to_verify':['Governing state law for %s (state: %s) - VERIFY'%(', '.join(grounds) or 'the denial', state_of((o or {}).get('court')) or '?'),'Concurrent-causation / anti-concurrent-cause rule (state-specific)','Appraisal clause scope'],'jurisdiction_research_required':True},
     'knowledge_categories':kc,
     'recommendation_tier':it.get('recommendation_tier','INSUFFICIENT EVIDENCE'),
     'mapped_playbooks':it.get('mapped_playbooks') or [],
     'source_documents':[{'file':c.get('file'),'page':c.get('page')} for c in concl[:4]],
     'verification_status':('SOURCE_EXTRACTED_UNVALIDATED' if genuine else 'TEMPLATE_NO_CARRIER_CONCLUSION'),
     'expert_review_status':'PENDING_EXPERT_REVIEW',
     'evidence_quality_score':(3 if genuine else 0)+(1 if it.get('scope_terms') else 0)+(1 if outcome_documented else 0)+(1 if ex else 0)+(1 if (it.get('photos',0) or 0)>=10 else 0),
     'related_intelligence_ids':[]}
    recs.append(rec)
    # relationship chain
    rels.append({'relationship_id':'CE-REL-%s'%cid.upper(),'source_case_ids':[folder],'loss_type':cat,
      'claim_problem':'%s loss; signals: %s'%(cat,', '.join(grounds) or 'scope dispute'),
      'possible_causes':grounds or ['covered peril vs excluded cause'],
      'evidence_requirements':inv[:6],'investigation_options':inv,
      'relevant_historical_case':folder,'potential_response_strategy':it.get('recommendation_tier'),
      'attorney_referral_required':bool(it.get('attorney_review_flag')),
      'mapped_playbooks':it.get('mapped_playbooks') or []})
# relate cases that share category + >=1 ground
bykey=collections.defaultdict(list)
for r in recs:
    bykey[r['claim_loss_intelligence']['loss_type']].append(r)
for r in recs:
    cat=r['claim_loss_intelligence']['loss_type']; g=set(r['carrier_position_intelligence']['denial_ground_signals'])
    rel=[x['intelligence_id'] for x in bykey[cat] if x['intelligence_id']!=r['intelligence_id'] and (g & set(x['carrier_position_intelligence']['denial_ground_signals']))][:6]
    r['related_intelligence_ids']=rel
# ---- playbooks enriched with supporting case IDs ----
GROUND_PLAY={'cosmetic':'D2A-COSMETIC-ONLY','no_functional_damage':'D2A-COSMETIC-ONLY','wear_and_tear':'D2A-WEAR-TEAR','maintenance':'D2A-MAINTENANCE','pre_existing':'D2A-PREEXISTING','insufficient_wind':'D2A-WIND-INSUFFICIENT','installation_defect':'D2A-INSTALLATION','excluded_cause':'D2A-EXCLUDED-CAUSE'}
pb_cases=collections.defaultdict(list)
for folder,it in intel.items():
    for g in (it.get('denial_grounds') or []):
        pid=GROUND_PLAY.get(g)
        if pid: pb_cases[pid].append('CE-INTEL-%s'%folder.split('_')[0].upper())
playbooks=[]
for p in plays:
    pid=p.get('record_id'); supp=sorted(set(pb_cases.get(pid,[])))
    q=dict(p); q['supporting_case_intelligence_ids']=supp; q['supporting_case_count']=len(supp); q['schema_version']='1.0'
    q['knowledge_category']='researcher_derived_framework (grounded in standards + the cited cases; NOT a guarantee of outcome)'
    playbooks.append(q)
with open(os.path.join(OUT,'CLAIM_INTELLIGENCE_RECORDS.jsonl'),'w',encoding='utf-8') as f:
    for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'CLAIM_INTELLIGENCE_RELATIONSHIPS.jsonl'),'w',encoding='utf-8') as f:
    for r in rels: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'CLAIM_STRATEGY_PLAYBOOKS.jsonl'),'w',encoding='utf-8') as f:
    for r in playbooks: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('KB BUILT | intelligence records',len(recs),'| relationships',len(rels),'| playbooks',len(playbooks))
print('  genuine carrier conclusion:',sum(1 for r in recs if r['carrier_position_intelligence']['has_genuine_carrier_conclusion']))
print('  with documented outcome:',sum(1 for r in recs if r['litigation_strategy_intelligence']['outcome_source'].startswith('documented')))
print('  evidence_quality_score>=4:',sum(1 for r in recs if r['evidence_quality_score']>=4))
