# -*- coding: utf-8 -*-
"""v1.2.1 Phase 1-3 - comprehensive statement extraction across ALL 359 cases. Reads each case's PDFs
page-by-page, classifies statements into the 11 types (classify11), de-identifies, dedups, and caps per
case/type to avoid bloat. Emits evidence_propositions_full.jsonl + per-case stats (_case_stats.jsonl)
used for issues, relationships, and the completion manifest. No invented findings; only source text."""
import os, sys, re, json, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify11 import classify, SUBSTANTIVE, mech_of, MECH
PKG=sys.argv[1]; PBIN=sys.argv[2]; OUT=sys.argv[3]
def pages(p,n=90):
    try: return (subprocess.run([os.path.join(PBIN,'pdftotext'),'-f','1','-l',str(n),p,'-'],capture_output=True,timeout=180).stdout or b'').decode('utf-8','ignore').split('\x0c')
    except Exception: return []
def deid(t):
    t=re.sub(r'(claim\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-CLAIM]',t,flags=re.I)
    t=re.sub(r'(policy\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-POLICY]',t,flags=re.I)
    return re.sub(r'\b\d{3}-\d{2}-\d{4}\b','[REDACTED-SSN]',t)
PERTYPE_CAP={'POLICY_LANGUAGE':2,'OTHER_SOURCE_FACT':2,'INSPECTION_OBSERVATION':3,'ESTIMATE_FINDING':2,
 'CARRIER_STATEMENT':3,'ENGINEER_OPINION':4,'EXPERT_OPINION':2,'POLICYHOLDER_ALLEGATION':3,
 'COURT_FINDING':2,'COURT_PROCEDURAL_RULING':2,'DOCUMENTED_OUTCOME':1}
folders=[f for f in sorted(os.listdir(PKG)) if f.startswith('case') and os.path.isdir(os.path.join(PKG,f))]
props=[]; stats=[]; pid=0
for idx,folder in enumerate(folders):
    cdir=os.path.join(PKG,folder); percap=collections.Counter(); caseprops=[]; tcount=collections.Counter()
    docfiles=[]
    for fn in sorted(os.listdir(cdir)):
        if not fn.lower().endswith('.pdf'): continue
        docfiles.append(fn)
        pth=os.path.join(cdir,fn)
        for pi,pg in enumerate(pages(pth)):
            pg=re.sub(r'[ \t]+',' ',pg)
            for s in re.split(r'(?<=[.!?])\s+', pg.replace('\n',' ')):
                s=s.strip()
                if not (25<len(s)<340): continue
                t=classify(s)
                if t=='SKIP' or t not in SUBSTANTIVE: continue
                tcount[t]+=1
                if percap[t]>=PERTYPE_CAP.get(t,2): continue
                percap[t]+=1; pid+=1
                m=mech_of(s, '')
                caseprops.append({'proposition_id':'CE-PROP2-%05d'%pid,'case_id':folder,'statement_type':t,
                  'factual_or_technical_statement':deid(s)[:300],'statement_author':{'CARRIER_STATEMENT':'carrier/adjuster','ENGINEER_OPINION':'carrier/insured engineer (report)','EXPERT_OPINION':'expert','POLICYHOLDER_ALLEGATION':'policyholder/plaintiff','INSPECTION_OBSERVATION':'inspector','ESTIMATE_FINDING':'estimator','POLICY_LANGUAGE':'policy form','COURT_FINDING':'court','COURT_PROCEDURAL_RULING':'court','DOCUMENTED_OUTCOME':'court docket','OTHER_SOURCE_FACT':'record'}.get(t,'record'),
                  'source_document':fn,'document_type':('engineering/forensic report' if 'report' in fn.lower() or t=='ENGINEER_OPINION' else 'estimate' if t=='ESTIMATE_FINDING' else 'court filing' if t in ('COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME') else 'exhibit'),
                  'source_page':pi+1,'supporting_passage':deid(s)[:260],'relevant_damage_mechanism':(m or None),
                  'evidentiary_limitations':'single filed exhibit; automated classification (not expert-verified); opposing-party material may not be present','verification_status':'SOURCE_EXTRACTED'})
    # keep case even if 0 props (reference)
    for p in caseprops: props.append(p)
    stats.append({'case_id':folder,'source_documents':docfiles,'num_documents':len(docfiles),
      'statement_type_counts':dict(tcount),'propositions_kept':len(caseprops),
      'has_carrier':tcount.get('CARRIER_STATEMENT',0)+tcount.get('ENGINEER_OPINION',0)>0,
      'has_court':tcount.get('COURT_FINDING',0)+tcount.get('COURT_PROCEDURAL_RULING',0)>0,
      'has_outcome':tcount.get('DOCUMENTED_OUTCOME',0)>0,'has_estimate':tcount.get('ESTIMATE_FINDING',0)>0})
    if (idx+1)%40==0: print('extracted',idx+1,'/',len(folders),'| props',len(props),flush=True)
with open(os.path.join(OUT,'evidence_propositions_full.jsonl'),'w',encoding='utf-8') as f:
    for r in props: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'_case_stats.jsonl'),'w',encoding='utf-8') as f:
    for r in stats: f.write(json.dumps(r,ensure_ascii=False)+'\n')
byt=collections.Counter(p['statement_type'] for p in props)
print('EXTRACT DONE | propositions',len(props),'| cases',len(stats))
print('by type:',dict(byt.most_common()))
print('cases with >=1 proposition:',sum(1 for s in stats if s['propositions_kept']>0))
