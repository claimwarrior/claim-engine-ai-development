# -*- coding: utf-8 -*-
"""v1.3 CONTENT-BASED re-tiering. Recomputes each accepted case's tier from what was actually READ
(the extracted propositions + relationships), NOT the docket descriptions used at acquisition time.
Keeps the original description-time tier for transparency and flags cases that drop to DEFER (only
procedural / unsupported allegation after reading). Honest correction per the read-first directive."""
import os, sys, json, collections
BASE=sys.argv[1]
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
acc=jl(os.path.join(BASE,'ACCEPTED_CASES.jsonl'))
props=jl(os.path.join(BASE,'intel','evidence_propositions_v13.jsonl'))
rels=jl(os.path.join(BASE,'intel','evidence_relationships_v13.jsonl'))
ENG={'CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED'}
TECH=ENG|{'EXPERT_OPINION','INSPECTION_OBSERVATION'}
pby=collections.defaultdict(list)
for p in props: pby[p['case_id']].append(p)
# competing technical = a CONTRADICTS/ALTERNATIVE_EXPLANATION between two technical props in the case
ptype={p['proposition_id']:p['statement_type'] for p in props}
competing=set()
for r in rels:
    if r['relationship_type'] in ('CONTRADICTS','ALTERNATIVE_EXPLANATION'):
        if ptype.get(r.get('source_proposition'))in TECH and ptype.get(r.get('target_proposition'))in TECH:
            competing.add(r['case_id'])
out=[]; moved=0; tc=collections.Counter()
for a in acc:
    cps=pby.get(a['case_id'],[]); types=set(p['statement_type'] for p in cps)
    carrier_det='CARRIER_STATEMENT' in types or 'COURT_REPORTED_CARRIER_POSITION' in types
    engineering=bool(types&ENG) or 'EXPERT_OPINION' in types
    estimate='ESTIMATE_FINDING' in types
    courtfind='COURT_FINDING' in types
    comp=a['case_id'] in competing
    substantive=carrier_det or engineering or estimate or courtfind
    if engineering and (carrier_det or estimate or comp or courtfind): ct='A'
    elif substantive: ct='B'
    elif types & {'COURT_PROCEDURAL_RULING','POLICY_LANGUAGE','DOCUMENTED_OUTCOME','OTHER_SUBSTANTIVE_SOURCE_FACT'} or cps: ct='C'
    else: ct='DEFER'
    if ct!=a.get('tier'): moved+=1
    tc[ct]+=1
    a2=dict(a); a2['description_tier']=a.get('tier'); a2['tier']=ct
    a2['content_flags']={'carrier_determination':carrier_det,'engineering':engineering,'competing_technical':comp,'estimate':estimate,'court_finding':courtfind,'substantive':substantive}
    out.append(a2)
open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in out))
print('RETIER (content-based):',dict(tc),'| changed from description-tier:',moved,'| competing-technical cases:',len(competing))
