# -*- coding: utf-8 -*-
"""Re-run the TIGHTENED 11-type classifier over already-extracted propositions (no PDF re-read).
Reassigns statement_type where the stricter rules disagree, and DROPS propositions that now classify
as SKIP (false positives - prayers-for-relief mislabeled as outcomes, motion captions as findings,
disclaimers as engineer opinions, pleading policy-references as policy wording). Honest: fewer, correct."""
import os, sys, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify11 import classify, SUBSTANTIVE
INP=sys.argv[1]; OUT=sys.argv[2]
AUTHOR={'CARRIER_STATEMENT':'carrier/adjuster','ENGINEER_OPINION':'carrier/insured engineer (report)','EXPERT_OPINION':'expert','POLICYHOLDER_ALLEGATION':'policyholder/plaintiff','INSPECTION_OBSERVATION':'inspector','ESTIMATE_FINDING':'estimator','POLICY_LANGUAGE':'policy form','COURT_FINDING':'court','COURT_PROCEDURAL_RULING':'court','DOCUMENTED_OUTCOME':'court docket','OTHER_SOURCE_FACT':'record'}
props=[json.loads(l) for l in open(INP,encoding='utf-8')]
kept=[]; changed=0; dropped=collections.Counter(); newcnt=collections.Counter()
for p in props:
    nt=classify(p['factual_or_technical_statement'])
    if nt=='SKIP' or nt not in SUBSTANTIVE:
        dropped[p['statement_type']]+=1; continue
    if nt!=p['statement_type']:
        changed+=1; p['statement_type']=nt; p['statement_author']=AUTHOR.get(nt,'record')
        p['document_type']=('engineering/forensic report' if nt=='ENGINEER_OPINION' else 'estimate' if nt=='ESTIMATE_FINDING' else 'court filing' if nt in ('COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME') else 'policy form' if nt=='POLICY_LANGUAGE' else p.get('document_type','exhibit'))
    newcnt[nt]+=1; kept.append(p)
with open(OUT,'w',encoding='utf-8') as f:
    for p in kept: f.write(json.dumps(p,ensure_ascii=False)+'\n')
print('RECLASSIFY: in',len(props),'-> kept',len(kept),'| reassigned',changed,'| dropped',sum(dropped.values()))
print('dropped by old type:',dict(dropped.most_common()))
print('new by type:',dict(newcnt.most_common()))
print('cases with >=1:',len(set(p['case_id'] for p in kept)))
