# -*- coding: utf-8 -*-
"""v1.2.1 Phase 4 - build evidence relationships between propositions WITHIN a case and the same damage
mechanism. Relationship type is inferred from each statement's stance (carrier-leaning: wear/excluded/
cosmetic/denied  vs  policyholder-leaning: covered/sudden/storm/direct-physical-loss). These are
AI_DERIVED (automated), never source-asserted; each row cites the two proposition ids + the basis.
Types: SUPPORTS CONTRADICTS QUALIFIES CORROBORATES ALTERNATIVE_EXPLANATION INCONCLUSIVE UNRELATED."""
import os, sys, re, json, collections, itertools
FULL=sys.argv[1]; OUT=sys.argv[2]
props=[json.loads(l) for l in open(FULL,encoding='utf-8')]
CARRIER_LEAN=re.compile(r'wear and tear|deterioration|cosmetic|pre-?exist|long-term|maintenance|not (covered|functional|storm|wind|hail)|no (functional|covered|storm|wind|hail) damage|excluded|denied|declined|age|settl(ing|ement)|seepage',re.I)
PH_LEAN=re.compile(r'covered|sudden|accidental|direct physical loss|storm|wind|hail|hurricane|wind-created opening|collapse|is entitled|wrongful|bad.?faith|breached|damage caused by (the )?(storm|wind|hail|hurricane|fire)',re.I)
def stance(p):
    t=p['factual_or_technical_statement']
    if p['statement_type']=='POLICY_LANGUAGE': return 'POLICY'
    c=len(CARRIER_LEAN.findall(t)); h=len(PH_LEAN.findall(t))
    if p['statement_type']=='POLICYHOLDER_ALLEGATION': h+=1
    if p['statement_type']=='CARRIER_STATEMENT': c+=1
    if c>h: return 'CARRIER'
    if h>c: return 'PH'
    return 'NEUTRAL'
by_cm=collections.defaultdict(list)
for p in props:
    if p.get('relevant_damage_mechanism'): by_cm[(p['case_id'],p['relevant_damage_mechanism'])].append(p)
rels=[]; rid=0
for (case,mech),ps in by_cm.items():
    if len(ps)<2: continue
    for a,b in itertools.combinations(ps,2):
        sa,sb=stance(a),stance(b)
        ta,tb=a['statement_type'],b['statement_type']
        if 'POLICY' in (sa,sb) and sa!=sb:
            rtype,basis='QUALIFIES','Policy wording defines the coverage boundary the other statement is measured against.'
        elif sa in ('CARRIER','PH') and sb in ('CARRIER','PH') and sa!=sb:
            rtype,basis='CONTRADICTS','Opposing stances on cause/coverage for the same mechanism.'
        elif sa==sb and sa in ('CARRIER','PH'):
            if ta==tb and ta in ('INSPECTION_OBSERVATION','ENGINEER_OPINION','EXPERT_OPINION'):
                rtype,basis='CORROBORATES','Two same-type findings pointing the same direction.'
            else:
                rtype,basis='SUPPORTS','Statements lean the same way on cause/coverage.'
        elif {ta,tb}=={'CARRIER_STATEMENT','ENGINEER_OPINION'} or {ta,tb}=={'ENGINEER_OPINION','INSPECTION_OBSERVATION'}:
            rtype,basis='ALTERNATIVE_EXPLANATION','Different proposed cause for the same observed condition.'
        else:
            rtype,basis='INCONCLUSIVE','Related to the same mechanism but stance is indeterminate from the extracted text.'
        rid+=1
        rels.append({'relationship_id':'CE-REL-%05d'%rid,'case_id':case,'damage_mechanism':mech,
          'proposition_a':a['proposition_id'],'proposition_a_type':ta,
          'proposition_b':b['proposition_id'],'proposition_b_type':tb,
          'relationship_type':rtype,'basis':basis,
          'derivation':'AI_DERIVED (automated stance comparison; not expert-verified)','verification_status':'AI_DERIVED'})
# cap per case to avoid combinatorial bloat: keep the most informative (non-INCONCLUSIVE first), max 25/case
bycase=collections.defaultdict(list)
for r in rels: bycase[r['case_id']].append(r)
kept=[]
order={'CONTRADICTS':0,'QUALIFIES':1,'ALTERNATIVE_EXPLANATION':2,'CORROBORATES':3,'SUPPORTS':4,'INCONCLUSIVE':5,'UNRELATED':6}
for case,rs in bycase.items():
    rs.sort(key=lambda r:order.get(r['relationship_type'],9))
    kept.extend(rs[:25])
with open(os.path.join(OUT,'evidence_relationships_v121.jsonl'),'w',encoding='utf-8') as f:
    for r in kept: f.write(json.dumps(r,ensure_ascii=False)+'\n')
byt=collections.Counter(r['relationship_type'] for r in kept)
print('RELATIONSHIPS:',len(kept),'across',len(bycase),'cases |',dict(byt.most_common()))
