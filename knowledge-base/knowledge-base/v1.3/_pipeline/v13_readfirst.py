# -*- coding: utf-8 -*-
"""v1.3 READ-FIRST processor. For every downloaded document it (1) reads the FULL text (pdftotext +
OCR sidecar fallback), (2) assigns a DOCUMENT_PROCESSING_STATUS (FULLY_READ/PARTIALLY_READ/OCR_REQUIRED/
OCR_FAILED/INACCESSIBLE/NOT_RELEVANT), (3) determines the document type FROM CONTENT (not the docket
title), (4) extracts content-based propositions with full page-level source references via classify13.
Emits: evidence_propositions_v13.jsonl, DOCUMENT_PROCESSING_STATUS.jsonl, CASE_TO_DOCUMENT_MAPPING.jsonl,
EVIDENCE_SOURCE_REFERENCES.jsonl, ISSUE_TO_SOURCE_MAPPING is written by v13_issues_rels afterwards.
Nothing is marked read from a title; only read text produces propositions."""
import os, sys, re, json, subprocess, collections, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify13 import classify, SUBSTANTIVE, mech_of
BASE=sys.argv[1]; PBIN=sys.argv[2]
SRC=os.path.join(BASE,'source_documents'); I=os.path.join(BASE,'intel'); os.makedirs(I,exist_ok=True)
accepted=[json.loads(l) for l in open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),encoding='utf-8')]
docman=[json.loads(l) for l in open(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),encoding='utf-8')]
docid_by_path={d['local_relative_path']:d['document_id'] for d in docman}
def pagetext(p,n=150):
    try: txt=(subprocess.run([os.path.join(PBIN,'pdftotext'),'-f','1','-l',str(n),p,'-'],capture_output=True,timeout=240).stdout or b'').decode('utf-8','ignore')
    except Exception: txt=''
    ocr=False
    if len(txt.strip())<200 and os.path.exists(p+'.ocr.txt'):
        try: txt=open(p+'.ocr.txt',encoding='utf-8').read(); ocr=True
        except Exception: pass
    return txt, ocr
def pagecount(p):
    try:
        o=subprocess.run([os.path.join(PBIN,'pdfinfo'),p],capture_output=True,timeout=60).stdout.decode('utf-8','ignore')
        for ln in o.splitlines():
            if ln.lower().startswith('pages:'): return int(ln.split(':')[1].strip())
    except Exception: pass
    return 0
PROP=re.compile(r'\b(roof|hail|wind|storm|hurricane|fire|smoke|soot|water|flood|plumb|pipe|leak|mold|foundation|settlement|structural|property damage|dwelling|first.?party|windstorm|tornado|lightning)\b',re.I)
# content-based document-type detection (read, not title)
def content_doctype(txt):
    t=txt.lower(); is_court=False; is_carrier=False
    if re.search(r'united states district court|in the (circuit|superior|district) court|memorandum (opinion|and order)|findings of fact|conclusions of law|it is (hereby )?ordered|the court (finds|concludes|holds)',t):
        is_court=True
    if re.search(r'to a reasonable degree of (engineering|scientific) (certainty|probability)|forensic (engineering|analysis)|it is (our|my) (professional )?opinion|professional engineer|\bp\.?e\.?\b.{0,40}(licen|seal)',t):
        return 'ENGINEER_REPORT',is_court,False
    if re.search(r'(we have|after) (completed|conducted|reviewed).{0,40}(claim|investigation)|coverage (determination|decision|is denied)|your claim (is|has been) (denied|closed)|reservation of rights|we (are|regret).{0,20}(dento|unable to|deny)',t):
        is_carrier=True; return 'CARRIER_LETTER',is_court,True
    if re.search(r'xactimate|line item|replacement cost value|actual cash value|overhead and profit|\brcv\b|\bacv\b',t):
        return 'ESTIMATE',is_court,False
    if re.search(r'industrial hygien|cause and origin|fire investigat|roofing (inspection|report)|plumbing (inspection|report)',t):
        return 'TECHNICAL_REPORT',is_court,False
    if is_court: return 'COURT_DECISION',True,False
    if re.search(r'policy number|declarations|endorsement|insuring agreement|perils insured against',t):
        return 'POLICY',is_court,False
    if re.search(r'complaint|plaintiff.{0,30}(alleg|aver)|jury (trial )?demand|cause of action',t):
        return 'PLEADING',is_court,False
    return 'OTHER',is_court,is_carrier
PERTYPE_CAP={'POLICY_LANGUAGE':3,'OTHER_SUBSTANTIVE_SOURCE_FACT':2,'INSPECTION_OBSERVATION':4,'ESTIMATE_FINDING':4,'CARRIER_STATEMENT':4,'COURT_REPORTED_CARRIER_POSITION':4,'CARRIER_ENGINEER_OPINION':5,'INDEPENDENT_ENGINEER_OPINION':5,'ENGINEER_OPINION_UNSPECIFIED':4,'EXPERT_OPINION':3,'POLICYHOLDER_ALLEGATION':3,'COURT_FINDING':3,'COURT_PROCEDURAL_RULING':2,'DOCUMENTED_OUTCOME':2}
AUTHOR={'CARRIER_STATEMENT':'carrier/adjuster','COURT_REPORTED_CARRIER_POSITION':'court (reporting carrier position)','CARRIER_ENGINEER_OPINION':'carrier-retained engineer','INDEPENDENT_ENGINEER_OPINION':'policyholder-retained/independent engineer','ENGINEER_OPINION_UNSPECIFIED':'engineer (retaining party not stated)','EXPERT_OPINION':'expert','POLICYHOLDER_ALLEGATION':'policyholder/plaintiff','INSPECTION_OBSERVATION':'inspector','ESTIMATE_FINDING':'estimator','POLICY_LANGUAGE':'policy form','COURT_FINDING':'court','COURT_PROCEDURAL_RULING':'court','DOCUMENTED_OUTCOME':'court docket','OTHER_SUBSTANTIVE_SOURCE_FACT':'record'}
def deid(t):
    t=re.sub(r'(claim\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-CLAIM]',t,flags=re.I)
    t=re.sub(r'(policy\s*(?:no\.?|number|#)[:\s]*)[A-Za-z0-9-]{4,}',r'\1[REDACTED-POLICY]',t,flags=re.I)
    return re.sub(r'\b\d{3}-\d{2}-\d{4}\b','[REDACTED-SSN]',t)
props=[]; pid=0; procstatus=[]; case2doc=collections.defaultdict(list); srcrefs=[]
for a in accepted:
    cid=a['case_id']; cdir=os.path.join(SRC,cid)
    if not os.path.isdir(cdir): continue
    for folder in sorted(os.listdir(cdir)):
        fdir=os.path.join(cdir,folder)
        if not os.path.isdir(fdir): continue
        for fn in sorted(os.listdir(fdir)):
            if not fn.lower().endswith('.pdf'): continue
            full=os.path.join(fdir,fn); rel='%s/%s/%s'%(cid,folder,fn); did=docid_by_path.get(rel,'')
            npages=pagecount(full); fulltext,ocr=pagetext(full)
            pagelist=fulltext.split('\x0c'); pages_with_text=sum(1 for pg in pagelist if len(pg.strip())>40)
            # processing status from what was actually read
            if not os.path.exists(full) or os.path.getsize(full)<500: status='INACCESSIBLE'
            elif len(fulltext.strip())<200 and ocr: status='OCR_FAILED'
            elif len(fulltext.strip())<200: status='OCR_REQUIRED'
            else:
                dt,is_court,is_carrier=content_doctype(fulltext)
                if not PROP.search(fulltext) and dt in ('OTHER','PLEADING'): status='NOT_RELEVANT'
                elif npages and pages_with_text>=max(1,int(0.6*npages)): status='FULLY_READ'
                else: status='PARTIALLY_READ'
            dt,is_court,is_carrier=content_doctype(fulltext) if len(fulltext.strip())>=200 else ('UNREADABLE',False,False)
            sha=hashlib.sha256(open(full,'rb').read()).hexdigest() if os.path.exists(full) else ''
            case2doc[cid].append(did)
            docprops=0
            if status in ('FULLY_READ','PARTIALLY_READ'):
                percap=collections.Counter()
                for pi,pg in enumerate(pagelist):
                    pg=re.sub(r'[ \t]+',' ',pg)
                    for s in re.split(r'(?<=[.!?])\s+', pg.replace('\n',' ')):
                        s=s.strip()
                        if not (25<len(s)<340): continue
                        t=classify(s, folder, doc_is_court=is_court, doc_is_carrier=is_carrier)
                        if t=='SKIP' or t not in SUBSTANTIVE: continue
                        if percap[t]>=PERTYPE_CAP.get(t,2): continue
                        percap[t]+=1; pid+=1; m=mech_of(s,'')
                        pidstr='CE-PROP3-%05d'%pid
                        props.append({'proposition_id':pidstr,'case_id':cid,'issue_id':None,'document_id':did,'original_filename':fn,'content_document_type':dt,'statement_type':t,'statement_author':AUTHOR.get(t,'record'),'factual_or_technical_statement':deid(s)[:300],'supporting_passage':deid(s)[:260],'source_page':pi+1,'relevant_damage_mechanism':(m or None),'evidentiary_limitations':'read from document text%s; automated classification (not expert-verified); retaining party only where stated'%(' via OCR' if ocr else ''),'verification_status':'SOURCE_EXTRACTED'})
                        srcrefs.append({'proposition_id':pidstr,'case_id':cid,'document_id':did,'original_filename':fn,'page':pi+1,'passage':deid(s)[:260],'statement_type':t,'verification_status':'SOURCE_EXTRACTED'})
                        docprops+=1
            procstatus.append({'document_id':did,'case_id':cid,'original_filename':fn,'local_relative_path':rel,'content_document_type':dt,'num_pages':npages,'pages_with_text':pages_with_text,'ocr_required':ocr,'processing_status':status,'propositions_extracted':docprops,'sha256':sha})
def dump(name,rows): open(os.path.join(BASE,name),'w',encoding='utf-8').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows))
open(os.path.join(I,'evidence_propositions_v13.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(p,ensure_ascii=False) for p in props))
dump('DOCUMENT_PROCESSING_STATUS.jsonl',procstatus)
dump('CASE_TO_DOCUMENT_MAPPING.jsonl',[{'case_id':c,'document_ids':v,'num_documents':len(v)} for c,v in case2doc.items()])
dump('EVIDENCE_SOURCE_REFERENCES.jsonl',srcrefs)
st=collections.Counter(x['processing_status'] for x in procstatus); byt=collections.Counter(p['statement_type'] for p in props)
print('READ-FIRST | docs',len(procstatus),'| propositions',pid)
print('processing status:',dict(st))
print('by type:',dict(byt.most_common()))
