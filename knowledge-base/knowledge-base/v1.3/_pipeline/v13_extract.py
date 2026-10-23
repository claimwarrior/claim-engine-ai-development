# -*- coding: utf-8 -*-
"""v1.3 Phases 7-9 - process each accepted case's downloaded documents into Claim Engine intelligence.
Page-by-page pdftotext -> sentence split -> classify12 (12 types, strict Phase-8 guards) -> de-identify
-> cap per case/type. Every proposition carries case_id, document_id (resolved from the source manifest),
original_filename, document_type, source_page, supporting_passage, statement_type, mechanism,
evidentiary_limitations, verification_status. Updates SOURCE_TO_INTELLIGENCE_MAPPING with the prop ids."""
import os, sys, re, json, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify12 import classify, SUBSTANTIVE, mech_of
BASE=sys.argv[1]; PBIN=sys.argv[2]
SRC=os.path.join(BASE,'source_documents')
accepted=[json.loads(l) for l in open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),encoding='utf-8')] if os.path.exists(os.path.join(BASE,'ACCEPTED_CASES.jsonl')) else []
docman=[json.loads(l) for l in open(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),encoding='utf-8')] if os.path.exists(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl')) else []
docid_by_path={d['local_relative_path']:d['document_id'] for d in docman}
docmeta_by_path={d['local_relative_path']:d for d in docman}
def pages(p,n=120):
    try: txt=(subprocess.run([os.path.join(PBIN,'pdftotext'),'-f','1','-l',str(n),p,'-'],capture_output=True,timeout=240).stdout or b'').decode('utf-8','ignore')
    except Exception: txt=''
    # fall back to an OCR sidecar for scanned PDFs with no usable text layer
    if len(txt.strip())<200 and os.path.exists(p+'.ocr.txt'):
        try: txt=open(p+'.ocr.txt',encoding='utf-8').read()
        except Exception: pass
    return txt.split('\x0c')
def deid(t):
    t=re.sub(r'(claim\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-CLAIM]',t,flags=re.I)
    t=re.sub(r'(policy\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-POLICY]',t,flags=re.I)
    return re.sub(r'\b\d{3}-\d{2}-\d{4}\b','[REDACTED-SSN]',t)
PERTYPE_CAP={'POLICY_LANGUAGE':3,'OTHER_SOURCE_FACT':2,'INSPECTION_OBSERVATION':4,'ESTIMATE_FINDING':4,
 'CARRIER_STATEMENT':4,'CARRIER_ENGINEER_OPINION':5,'INDEPENDENT_ENGINEER_OPINION':5,'ENGINEER_OPINION_UNSPECIFIED':4,
 'EXPERT_OPINION':3,'POLICYHOLDER_ALLEGATION':3,'COURT_FINDING':3,'COURT_PROCEDURAL_RULING':2,'DOCUMENTED_OUTCOME':2}
AUTHOR={'CARRIER_STATEMENT':'carrier/adjuster','CARRIER_ENGINEER_OPINION':'carrier-retained engineer','INDEPENDENT_ENGINEER_OPINION':'policyholder-retained/independent engineer','ENGINEER_OPINION_UNSPECIFIED':'engineer (retaining party not stated in text)','EXPERT_OPINION':'expert','POLICYHOLDER_ALLEGATION':'policyholder/plaintiff','INSPECTION_OBSERVATION':'inspector','ESTIMATE_FINDING':'estimator','POLICY_LANGUAGE':'policy form','COURT_FINDING':'court','COURT_PROCEDURAL_RULING':'court','DOCUMENTED_OUTCOME':'court docket','OTHER_SOURCE_FACT':'record'}
props=[]; pid=0; casestats=[]
prop_ids_by_doc=collections.defaultdict(list)
doc_status=[]   # per-doc text/OCR status (Phase 11)
for a in accepted:
    cid=a['case_id']; cdir=os.path.join(SRC,cid)
    if not os.path.isdir(cdir): continue
    percap=collections.Counter(); tcount=collections.Counter(); caseprops=[]
    for folder in sorted(os.listdir(cdir)):
        fdir=os.path.join(cdir,folder)
        if not os.path.isdir(fdir): continue
        for fn in sorted(os.listdir(fdir)):
            if not fn.lower().endswith('.pdf'): continue
            relpath='%s/%s/%s'%(cid,folder,fn)
            did=docid_by_path.get(relpath,''); dmeta=docmeta_by_path.get(relpath,{})
            dtype=dmeta.get('statement_hint','')
            pgs=pages(os.path.join(fdir,fn)); textlen=sum(len(x.strip()) for x in pgs)
            doc_status.append({'document_id':did,'case_id':cid,'local_relative_path':relpath,
              'chars_extracted':textlen,'ocr_status':('ok' if textlen>200 else 'needs_ocr'),
              'extraction_status':('extracted' if textlen>200 else 'no_text_layer')})
            for pi,pg in enumerate(pgs):
                pg=re.sub(r'[ \t]+',' ',pg)
                for s in re.split(r'(?<=[.!?])\s+', pg.replace('\n',' ')):
                    s=s.strip()
                    if not (25<len(s)<340): continue
                    t=classify(s, folder)
                    if t=='SKIP' or t not in SUBSTANTIVE: continue
                    tcount[t]+=1
                    if percap[t]>=PERTYPE_CAP.get(t,2): continue
                    percap[t]+=1; pid+=1
                    m=mech_of(s,'')
                    pidstr='CE-PROP3-%05d'%pid
                    prop_ids_by_doc[relpath].append(pidstr)
                    caseprops.append({'proposition_id':pidstr,'case_id':cid,'issue_id':None,'document_id':did,
                      'original_filename':fn,'document_type':folder,'doc_evidence_type':dtype,
                      'statement_type':t,'statement_author':AUTHOR.get(t,'record'),
                      'factual_or_technical_statement':deid(s)[:300],'supporting_passage':deid(s)[:260],
                      'source_page':pi+1,'relevant_damage_mechanism':(m or None),
                      'evidentiary_limitations':'filed exhibit; automated classification (not expert-verified); retaining party used only where stated in text','verification_status':'SOURCE_EXTRACTED'})
    props.extend(caseprops)
    casestats.append({'case_id':cid,'tier':a['tier'],'category':a['category'],'propositions':len(caseprops),'statement_type_counts':dict(tcount)})
with open(os.path.join(BASE,'intel','evidence_propositions_v13.jsonl'),'w',encoding='utf-8') as f:
    for r in props: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(BASE,'intel','_case_extract_stats.jsonl'),'w',encoding='utf-8') as f:
    for r in casestats: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(BASE,'intel','_doc_text_status.jsonl'),'w',encoding='utf-8') as f:
    for r in doc_status: f.write(json.dumps(r,ensure_ascii=False)+'\n')
# refresh source->intelligence mapping with proposition ids
mapping=[]
for d in docman:
    mapping.append({'document_id':d['document_id'],'case_id':d['case_id'],'original_filename':d['original_filename'],'local_relative_path':d['local_relative_path'],'proposition_ids':prop_ids_by_doc.get(d['local_relative_path'],[]),'num_propositions':len(prop_ids_by_doc.get(d['local_relative_path'],[]))})
open(os.path.join(BASE,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in mapping))
byt=collections.Counter(p['statement_type'] for p in props)
print('EXTRACT v13 | cases',len(casestats),'| propositions',pid)
print('by type:',dict(byt.most_common()))
print('docs with >=1 prop:',sum(1 for v in prop_ids_by_doc.values() if v),'/',len(docman))
