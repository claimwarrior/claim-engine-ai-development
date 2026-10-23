# -*- coding: utf-8 -*-
"""v1.3 - derive issue records (CE-ISSUE3-*) and evidence relationships (CE-REL3-*) from the v13
propositions. Issues: one per (case, mechanism) with a documented carrier/engineer position OR a
policyholder allegation; captures carrier vs independent engineer separately, estimate disagreement,
documented outcome, and the supporting proposition ids. Relationships: meaning-based (not party-based)
stance comparison within a case+mechanism. All AI_DERIVED where inferred; source-extracted where quoted."""
import os, sys, json, collections, itertools, re, hashlib
BASE=sys.argv[1]
props=[json.loads(l) for l in open(os.path.join(BASE,'intel','evidence_propositions_v13.jsonl'),encoding='utf-8')]
DQ={'roof_wind_hail':'Whether the roof/wind/hail damage was caused by a covered event or by deterioration/installation.',
 'water_plumbing':'Whether the water damage was a covered sudden discharge or excluded long-term seepage/wear.',
 'fire_smoke':'Whether the smoke/soot/fire damage is covered or pre-existing/cosmetic, and the restoration scope.',
 'structural_foundation':'Whether the movement/cracking was a covered sudden cause or excluded settlement.',
 'commercial_bi':'Whether the business-interruption loss falls within the covered period of restoration.',
 'other_losses':'The disputed cause/scope of the claimed loss.'}
ENG={'CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED'}
DISPUTE=ENG|{'CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION','POLICYHOLDER_ALLEGATION','COURT_FINDING'}
by_case=collections.defaultdict(list)
for p in props: by_case[p['case_id']].append(p)
issues=[]; seq=0; prop2issue={}
for case,cps in by_case.items():
    mechs=collections.defaultdict(list)
    for p in cps:
        if p['statement_type'] in DISPUTE and p.get('relevant_damage_mechanism'):
            mechs[p['relevant_damage_mechanism']].append(p)
    for m,mps in mechs.items():
        carrier=[p for p in mps if p['statement_type'] in ('CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION')]
        ceng=[p for p in mps if p['statement_type']=='CARRIER_ENGINEER_OPINION']
        ieng=[p for p in mps if p['statement_type']=='INDEPENDENT_ENGINEER_OPINION']
        ueng=[p for p in mps if p['statement_type']=='ENGINEER_OPINION_UNSPECIFIED']
        alleg=[p for p in mps if p['statement_type']=='POLICYHOLDER_ALLEGATION']
        if not (carrier or ceng or ieng or ueng or alleg): continue
        seq+=1; iid='CE-ISSUE3-'+hashlib.sha256((case+':'+m).encode()).hexdigest()[:24]
        cp=(carrier+ceng)[0] if (carrier or ceng) else None
        est=[p for p in cps if p['statement_type']=='ESTIMATE_FINDING']
        outc=next((p for p in cps if p['statement_type']=='DOCUMENTED_OUTCOME'),None)
        court=[p for p in cps if p['statement_type']=='COURT_FINDING']
        supp=[p['proposition_id'] for p in mps[:10]]
        for pidx in supp: prop2issue[pidx]=iid
        issues.append({'issue_id':iid,'parent_case_id':case,'damage_mechanism':m,'loss_type':m,
          'disputed_question':DQ.get(m,DQ['other_losses']),
          'carrier_position':{'documented':bool(carrier or ceng),'statement':(cp['factual_or_technical_statement'] if cp else None),'source_document_id':(cp['document_id'] if cp else None),'source_page':(cp['source_page'] if cp else None),'via':('carrier_engineer' if ceng else 'carrier_adjuster' if carrier else None)},
          'carrier_engineering_findings':[p['factual_or_technical_statement'] for p in ceng[:2]],
          'independent_engineering_findings':[p['factual_or_technical_statement'] for p in ieng[:2]],
          'unspecified_engineering_findings':[p['factual_or_technical_statement'] for p in ueng[:2]],
          'policyholder_position':{'documented':bool(alleg),'statement':(alleg[0]['factual_or_technical_statement'] if alleg else None)},
          'competing_technical_evidence':bool((ceng or carrier) and (ieng or ueng)),
          'estimate_disagreement':{'documented':bool(est),'example':(est[0]['factual_or_technical_statement'] if est else None)},
          'court_finding':(court[0]['factual_or_technical_statement'] if court else None),
          'documented_outcome':(outc['factual_or_technical_statement'] if outc else None),
          'supporting_evidence_proposition_ids':supp,
          'confidence':('SOURCE_ESTABLISHED' if (carrier or ceng or ieng) else 'ALLEGATION_ONLY'),
          'verification_status':'PROVISIONAL_AI_DERIVED','origin':'v1.3_expansion'})
with open(os.path.join(BASE,'intel','claim_issues_v13.jsonl'),'w',encoding='utf-8') as f:
    for i in issues: f.write(json.dumps(i,ensure_ascii=False)+'\n')
# ISSUE_TO_SOURCE_MAPPING: each issue -> the documents+pages of its supporting propositions
pby_id={p['proposition_id']:p for p in props}
i2s=[]
for i in issues:
    refs=[{'proposition_id':x,'document_id':pby_id.get(x,{}).get('document_id'),'page':pby_id.get(x,{}).get('source_page')} for x in i['supporting_evidence_proposition_ids']]
    i2s.append({'issue_id':i['issue_id'],'case_id':i['parent_case_id'],'damage_mechanism':i['damage_mechanism'],'source_references':refs,'source_document_ids':sorted(set(r['document_id'] for r in refs if r['document_id']))})
open(os.path.join(BASE,'ISSUE_TO_SOURCE_MAPPING.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in i2s))
# back-link issue ids onto propositions
for p in props: p['issue_id']=prop2issue.get(p['proposition_id'])
open(os.path.join(BASE,'intel','evidence_propositions_v13.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(p,ensure_ascii=False) for p in props))
# ---- relationships (meaning-based) ----
CARRIER_LEAN=re.compile(r'wear and tear|deterioration|cosmetic|pre-?exist|long-term|maintenance|not (covered|functional|storm|wind|hail)|no (functional|covered|storm|wind|hail) damage|excluded|denied|declined|seepage|settl(ing|ement)',re.I)
PH_LEAN=re.compile(r'covered|sudden|accidental|direct physical loss|storm|wind|hail|hurricane|wind-created opening|collapse|is entitled|wrongful|bad.?faith|breached|caused by (the )?(storm|wind|hail|hurricane|fire)',re.I)
def stance(p):
    t=p['factual_or_technical_statement']
    if p['statement_type']=='POLICY_LANGUAGE': return 'POLICY'
    c=len(CARRIER_LEAN.findall(t)); h=len(PH_LEAN.findall(t))
    if p['statement_type']=='POLICYHOLDER_ALLEGATION': h+=1
    if p['statement_type'] in ('CARRIER_STATEMENT','COURT_REPORTED_CARRIER_POSITION'): c+=1
    return 'CARRIER' if c>h else 'PH' if h>c else 'NEUTRAL'
by_cm=collections.defaultdict(list)
for p in props:
    if p.get('relevant_damage_mechanism'): by_cm[(p['case_id'],p['relevant_damage_mechanism'])].append(p)
rels=[]; rid=0; order={'POTENTIAL_CONTRADICTION':0,'QUALIFIES':1,'ALTERNATIVE_EXPLANATION':2,'CORROBORATES':3,'SUPPORTS':4,'INCONCLUSIVE':5}
for (case,mech),ps in by_cm.items():
    if len(ps)<2: continue
    local=[]
    for a,b in itertools.combinations(ps,2):
        sa,sb=stance(a),stance(b); ta,tb=a['statement_type'],b['statement_type']
        if 'POLICY' in (sa,sb) and sa!=sb: rt,bs='QUALIFIES','Policy wording bounds the other statement.'
        elif sa in('CARRIER','PH') and sb in('CARRIER','PH') and sa!=sb: rt,bs='POTENTIAL_CONTRADICTION','Opposing keyword stances (not a verified technical contradiction) on cause/coverage (compared by finding, not party).'
        elif sa==sb and sa in('CARRIER','PH'):
            rt,bs=('CORROBORATES','Same-direction findings of the same type.') if ta==tb and ta in ENG|{'INSPECTION_OBSERVATION'} else ('SUPPORTS','Findings lean the same way.')
        elif {ta,tb}&ENG and len({ta,tb}&ENG)>=1 and ('CARRIER_ENGINEER_OPINION' in (ta,tb) and ('INDEPENDENT_ENGINEER_OPINION' in (ta,tb))):
            rt,bs='ALTERNATIVE_EXPLANATION','Opposing-retained engineers; compare actual findings, not retention.'
        else: rt,bs='INCONCLUSIVE','Same mechanism, stance indeterminate from extracted text.'
        rid+=1; local.append({'relationship_id':'CE-REL3-'+hashlib.sha256((a['proposition_id']+':'+b['proposition_id']).encode()).hexdigest()[:24],'case_id':case,'damage_mechanism':mech,'source_proposition':a['proposition_id'],'proposition_a_type':ta,'target_proposition':b['proposition_id'],'proposition_b_type':tb,'relationship_type':rt,'specific_reason':bs,'relationship_basis':'analytically_inferred','provisional':True,'derivation':'AI_DERIVED stance comparison of the read passages; PROVISIONAL until verified against the source material','verification_status':'PROVISIONAL_AI_DERIVED'})
    local.sort(key=lambda r:order.get(r['relationship_type'],9)); rels.extend(local[:30])
open(os.path.join(BASE,'intel','evidence_relationships_v13.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rels))
bt=collections.Counter(r['relationship_type'] for r in rels)
print('ISSUES v13:',len(issues),'| props linked:',sum(1 for p in props if p.get("issue_id")),'| RELATIONSHIPS:',len(rels),dict(bt.most_common()))
print('competing-technical-evidence issues:',sum(1 for i in issues if i['competing_technical_evidence']))
