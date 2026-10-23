# -*- coding: utf-8 -*-
"""Phase 2 - evidence propositions. For each SOURCE-SUPPORTED issue, represent the documented finding as a
structured proposition tied to the disputed question, classified relative to that issue, with pinpoint
source. No invented findings; classification is by the finding's substance (not an assumption that the
carrier is wrong). Outputs evidence_propositions.jsonl, evidence_issue_relationships.jsonl,
evidence_source_references.jsonl, evidence_intelligence_schema.json."""
import os, sys, re, json
ISSUES=sys.argv[1]; OUT=sys.argv[2]
issues=[json.loads(l) for l in open(ISSUES,encoding='utf-8')]
ADVERSE=re.compile(r'no (functional|covered|storm|wind|hail|hurricane) damage|wear and tear|deterioration|cosmetic|pre-?existing|not (caused|the result|covered)|long-term|maintenance|age-related|no coverage|not functional|did not (reveal|find)|no damage',re.I)
AFFIRM=re.compile(r'(consistent with|caused by|attributable to|evidence of).{0,40}(hail|wind|storm|impact|fire|water|covered)|traumatic impact|storm-created|damage (was|is) (the result of|caused by)',re.I)
DQ={'roof_wind_hail':'Whether the roof damage was caused by a covered wind/hail event or by age-related deterioration/installation.',
 'water_plumbing':'Whether the water damage resulted from a sudden/accidental discharge (covered) or long-term seepage/wear (often excluded).',
 'fire_smoke':'Whether the smoke/soot damage is covered fire-related contamination or pre-existing/cosmetic residue.',
 'structural_foundation':'Whether the movement/cracking resulted from a covered sudden cause or pre-existing/long-term settlement (often excluded).',
 'commercial_bi':'Whether the claimed business-interruption loss falls within the covered period of restoration.',
 'other_losses':'The disputed cause/scope of the claimed loss.'}
def etype(stmt, speaker):
    if re.search(r'it is (our|my) opinion|inspection|investigation|engineer|forensic|test|to a reasonable degree',stmt,re.I): return 'engineering/forensic opinion'
    if re.search(r'adjuster|coverage concern|underwriting|claim',stmt,re.I): return 'adjuster/claim statement'
    return 'documented statement'
props=[]; rels=[]; srcs=[]; n=0
for iss in issues:
    cp=iss.get('carrier_position') or {}
    if not cp.get('documented'): continue
    stmt=cp.get('statement') or ''
    if len(stmt)<30: continue
    n+=1; pid='CE-PROP-%04d'%n; mech=iss['damage_mechanism']
    adverse=bool(ADVERSE.search(stmt)); affirm=bool(AFFIRM.search(stmt))
    if adverse and not affirm:
        supports='deterioration/non-covered-cause hypothesis (favors carrier)'; cls='SUPPORTS_CARRIER'
    elif affirm and not adverse:
        supports='covered-peril hypothesis (favors policyholder)'; cls='SUPPORTS_POLICYHOLDER'
    elif affirm and adverse:
        supports='mixed - statement references both a covered indicator and a non-covered cause'; cls='INCONCLUSIVE'
    else:
        supports='undetermined from this passage alone'; cls='INCONCLUSIVE'
    props.append({'proposition_id':pid,'parent_issue_id':iss['issue_id'],'parent_case':iss['parent_case'],
      'disputed_question':DQ.get(mech,DQ['other_losses']),'damage_mechanism':mech,
      'documented_finding':stmt[:280],'evidence_type':etype(stmt,cp.get('speaker')),
      'speaker':cp.get('speaker') or 'carrier/engineer (report)','possible_relevance':supports,
      'limitations':'Single filed exhibit; this passage may not address other documented indicators; opposing-party evidence is not present in this record. Attribution is automated, not expert-verified.',
      'missing_information':'the opposing-party report/estimate; the full denial letter; field test data',
      'investigation_methods':iss.get('investigation_methods',[])[:6],
      'documented_outcome':(iss.get('outcome') or {}).get('value'),
      'provenance':'SOURCE_EXTRACTED','verification_status':'UNVERIFIED (automated attribution)'})
    rels.append({'proposition_id':pid,'issue_id':iss['issue_id'],'classification':cls,
      'position_being_related':'the carrier denial/limitation position on this issue',
      'passage':stmt[:200],'basis':'classified by the substance of the documented finding, not an assumption about who is correct'})
    srcs.append({'proposition_id':pid,'case':iss['parent_case'],'source_file':cp.get('source_file'),'source_page':cp.get('source_page'),
      'passage':stmt[:240],'statement_type':'CARRIER_ENGINEER_CONCLUSION','verification':'SOURCE_EXTRACTED (automated)'})
with open(os.path.join(OUT,'evidence_propositions.jsonl'),'w',encoding='utf-8') as f:
    for r in props: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'evidence_issue_relationships.jsonl'),'w',encoding='utf-8') as f:
    for r in rels: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'evidence_source_references.jsonl'),'w',encoding='utf-8') as f:
    for r in srcs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
schema={'schema_version':'1.2','proposition_fields':['proposition_id','parent_issue_id','parent_case','disputed_question','damage_mechanism','documented_finding','evidence_type','speaker','possible_relevance','limitations','missing_information','investigation_methods','documented_outcome','provenance','verification_status'],
 'relationship_classifications':['SUPPORTS_CARRIER','CONTRADICTS_CARRIER','SUPPORTS_POLICYHOLDER','SUPPORTS_ALTERNATIVE_HYPOTHESIS','INCONCLUSIVE','UNRELATED','UNVERIFIABLE'],
 'rules':['a classification is tied to a specific proposition + issue (never a whole document)','the carrier is not assumed wrong','populate only fields the source supports']}
json.dump(schema, open(os.path.join(OUT,'evidence_intelligence_schema.json'),'w',encoding='utf-8'), indent=1)
import collections
print('PROPOSITIONS',len(props),'| classifications',dict(collections.Counter(r['classification'] for r in rels)))
