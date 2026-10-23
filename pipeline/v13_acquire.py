# -*- coding: utf-8 -*-
"""v1.3 evidence-first acquirer (Phases 2-6,11,12,14). Docket-level, multi-document-per-case.
 1) Harvest candidate DOCKETS via evidence-biased RECAP search (type=rd), dedup vs the existing 359.
 2) For each candidate docket: one recap-documents call -> ALL available docs -> classify each by type.
 3) Score evidence value, assign Tier A/B/C/REJECT, download high-value docs into a structured repo.
Resumable + incremental: re-running skips dockets already resolved. Static document downloads are free
and unlimited; only the search + docket-list calls are rate-limited (429 -> Retry-After backoff).
NO paid charges: only is_available (already in free RECAP) docs are fetched. $0."""
import json, os, sys, time, re, urllib.request, urllib.parse, collections, hashlib
TOK=open(sys.argv[1],encoding='utf-8').read().strip()
BASE=sys.argv[2]                      # v13 working dir
DEDUP=set(x.strip() for x in open(sys.argv[3],encoding='utf-8') if x.strip())  # existing docket ids
TARGET_ACCEPT=int(sys.argv[4]) if len(sys.argv)>4 else 100
HARVEST_PAGES=int(sys.argv[5]) if len(sys.argv)>5 else 4
UA='ClaimEngine-research/1.3'
SRCROOT=os.path.join(BASE,'source_documents'); os.makedirs(SRCROOT,exist_ok=True)
STATE=os.path.join(BASE,'_acquire_state.json')
def call(url):
    req=urllib.request.Request(url,headers={'Authorization':'Token '+TOK,'User-Agent':UA})
    for a in range(7):
        try:
            with urllib.request.urlopen(req,timeout=90) as r: return r.getcode(), json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==429:
                w=int(e.headers.get('Retry-After','30') or 30); print('  429 wait',min(w,60),flush=True); time.sleep(min(w,60)); continue
            if e.code in (500,502,503): time.sleep(8); continue
            raise
        except Exception:
            if a==6: raise
            time.sleep(5)
    raise RuntimeError('retries exhausted')
def dl(storage_url, dest):
    req=urllib.request.Request(storage_url,headers={'User-Agent':UA})
    for a in range(4):
        try:
            with urllib.request.urlopen(req,timeout=180) as r: data=r.read()
            open(dest,'wb').write(data); return len(data)
        except Exception:
            if a==3: return 0
            time.sleep(4)
    return 0
# ---- evidence-biased queries per mechanism (priority weights from the Phase-1 matrix) ----
Q=[('roof_wind_hail','hail damage roof insurance engineer report denial'),('roof_wind_hail','wind roof shingles insurance engineer estimate'),
 ('roof_wind_hail','cosmetic functional hail roof insurance expert report'),('roof_wind_hail','tile roof hail wind insurance claim engineer'),
 ('roof_wind_hail','TPO EPDM commercial roof hail insurance forensic'),('roof_wind_hail','storm created opening roof interior water insurance'),
 ('water_plumbing','pipe burst water damage insurance engineer report'),('water_plumbing','long term seepage water damage insurance expert'),
 ('water_plumbing','plumbing supply line failure water insurance estimate'),('water_plumbing','sewer backup water damage insurance engineer'),
 ('water_plumbing','slab leak water damage insurance forensic report'),('water_plumbing','mold water intrusion insurance expert duration'),
 ('fire_smoke','fire damage insurance cause origin expert report'),('fire_smoke','smoke soot contamination insurance industrial hygiene'),
 ('fire_smoke','fire damage restoration scope insurance estimate'),('fire_smoke','HVAC smoke contamination insurance expert report'),
 ('structural_foundation','foundation settlement movement insurance engineer report'),('structural_foundation','differential settlement structural insurance forensic'),
 ('structural_foundation','soil drainage foundation insurance geotechnical report'),
 ('commercial_bi','business interruption period restoration insurance accounting'),('commercial_bi','commercial property damage insurance forensic engineer'),
 ('commercial_bi','extra expense lost income insurance claim forensic accounting'),
 ('other_losses','lightning damage insurance engineer report'),('other_losses','freeze burst pipe insurance estimate engineer'),]
# ---- document-type classifier (Phase 4 evidence categories) ----
def doctype(desc):
    d=(desc or '').lower()
    if re.search(r'denial|declin|coverage (determination|decision|position)|reservation of rights|disclaim',d): return ('carrier','DENIAL_OR_COVERAGE_LETTER',9)
    if re.search(r'engineer|forensic|haag|cause and origin|origin and cause|structural (eval|analysis)',d): return ('engineering','ENGINEER_REPORT',10)
    if re.search(r'industrial hygien|fire investigat|cause.{0,10}origin|roofing report|plumbing report|building consultant|consultant report|inspection report',d): return ('engineering','TECHNICAL_REPORT',8)
    if re.search(r'estimate|xactimate|scope of (repair|work)|appraisal award|supplement|repair cost',d): return ('estimates','ESTIMATE',8)
    if re.search(r'expert (report|declaration|witness|disclosure)|affidavit of|declaration of [a-z]',d): return ('expert','EXPERT_REPORT',7)
    if re.search(r'deposition',d): return ('litigation','DEPOSITION',5)
    if re.search(r'polic(y|ies)|endorsement|declarations page|coverage form|insuring agreement',d): return ('policy','POLICY',6)
    if re.search(r'photo|photograph|\bfigures?\b',d): return ('photos','PHOTOS',4)
    if re.search(r'findings of fact|conclusions of law|opinion|memorandum (opinion|and order)|summary judgment|verdict|judgment',d): return ('court','COURT_DECISION',7)
    if re.search(r'\border\b|notice|scheduling|minute|docket|motion to|stipulation',d): return ('litigation','PROCEDURAL',1)
    if re.search(r'complaint|petition|answer|counterclaim',d): return ('litigation','PLEADING',2)
    if re.search(r'exhibit',d): return ('litigation','EXHIBIT',3)
    return ('litigation','OTHER',1)
NEG=('dylann','criminal','psychiatr','sentenc','indictment','habeas','immigration','patent','trademark','controlled substance','plea agreement','securities fraud','antitrust','erisa benefit','opioid','class action settlement administ')
PROP=re.compile(r'\b(roof|hail|wind|storm|hurricane|fire|smoke|soot|water|flood|plumb|pipe|leak|mold|foundation|settlement|structural|property damage|dwelling|first.?party|windstorm|tornado|lightning)\b',re.I)
HICAP_PER_CASE=14
def propgate(name, descs):
    ctx=(name+' '+' '.join(descs)).lower()
    if any(n in ctx for n in NEG): return False
    return bool(PROP.search(ctx))
# ---- resume state ----
state=json.load(open(STATE,encoding='utf-8')) if os.path.exists(STATE) else {'resolved_dockets':{}, 'accepted':[], 'next_case':1, 'calls':0, 'candidates':{}}
resolved=state['resolved_dockets']; accepted=state['accepted']
def save_state():
    json.dump(state,open(STATE,'w',encoding='utf-8'))
def write_manifests():
    docs=[]; mapping=[]
    for a in accepted:
        for dd in a['documents']:
            docs.append(dd); mapping.append({'document_id':dd['document_id'],'case_id':a['case_id'],'original_filename':dd['original_filename'],'local_relative_path':dd['local_relative_path'],'proposition_ids':[]})
    open(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in docs))
    open(os.path.join(BASE,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in mapping))
    open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps({k:v for k,v in a.items() if k!='documents'}|{'num_documents':len(a['documents'])},ensure_ascii=False) for a in accepted))
# ================= STAGE 1: harvest candidate dockets =================
SEARCH='https://www.courtlistener.com/api/rest/v4/search/'
cand=state['candidates']   # docket_id -> {category, caseName, court, docketNumber, hint_types:set}
print('STAGE1 harvest | existing-dedup=%d | already-accepted=%d'%(len(DEDUP),len(accepted)),flush=True)
for cat,q in Q:
    if len([a for a in accepted])>=TARGET_ACCEPT: break
    url=SEARCH+'?'+urllib.parse.urlencode({'q':q,'type':'rd','page_size':40,'order_by':'score desc'})
    page=0
    while url and page<HARVEST_PAGES:
        try: code,d=call(url); state['calls']+=1
        except Exception as e: print('  harvest stop',q[:30],e,flush=True); break
        page+=1; add=0
        for r in (d.get('results') or []):
            did=str(r.get('docket_id') or '')
            if not did or did in DEDUP: continue
            if not (r.get('is_available') and r.get('filepath_local')):
                pass  # still note the docket; we'll fetch its full list
            c=cand.setdefault(did,{'docket_id':did,'category':cat,'caseName':r.get('caseName') or '','court':r.get('court') or '','docketNumber':r.get('docketNumber') or '','hint':[]})
            dt=doctype(r.get('description')); c['hint'].append(dt[1]); add+=1
        print('  [%s] "%s" p%d +%d cand=%d (calls=%d)'%(cat,q[:28],page,add,len(cand),state['calls']),flush=True)
        url=d.get('next'); save_state(); time.sleep(11)
print('STAGE1 done | candidate dockets=%d'%len(cand),flush=True)
# rank candidates: those whose harvest hints already show high-value doc types first
HV={'ENGINEER_REPORT','TECHNICAL_REPORT','DENIAL_OR_COVERAGE_LETTER','ESTIMATE','EXPERT_REPORT','COURT_DECISION'}
ranked=sorted(cand.values(), key=lambda c: -sum(1 for h in c['hint'] if h in HV))
# ================= STAGE 2: resolve each docket -> docs -> score/tier/download =================
DOCS='https://www.courtlistener.com/api/rest/v4/recap-documents/'
for c in ranked:
    if len(accepted)>=TARGET_ACCEPT: break
    did=c['docket_id']
    if did in resolved: continue
    url=DOCS+'?'+urllib.parse.urlencode({'docket_entry__docket':did,'is_available':'true','page_size':60})
    alldocs=[]; pg=0
    while url and pg<3:
        try: code,d=call(url); state['calls']+=1
        except Exception as e: print('  doc-list stop',did,e,flush=True); break
        pg+=1
        for r in (d.get('results') or []):
            if r.get('is_available') and r.get('filepath_local'):
                alldocs.append({'document_number':r.get('document_number'),'description':r.get('description') or '','page_count':r.get('page_count') or 0,'filepath_local':r.get('filepath_local')})
        url=d.get('next'); time.sleep(7)
    resolved[did]=len(alldocs)
    descs=[x['description'] for x in alldocs]
    if not alldocs or not propgate(c['caseName'],descs):
        resolved[did]='rejected_nonprop_or_empty'; save_state(); continue
    # classify docs, pick high-value to download
    typed=[]
    for x in alldocs:
        folder,stype,score=doctype(x['description']); typed.append((score,folder,stype,x))
    typed.sort(key=lambda t:-t[0])
    present=set(t[2] for t in typed)
    # evidence value score
    ev=0
    ev+= 10 if 'ENGINEER_REPORT' in present else 0
    ev+= 6 if 'TECHNICAL_REPORT' in present else 0
    ev+= 8 if 'DENIAL_OR_COVERAGE_LETTER' in present else 0
    ev+= 7 if 'ESTIMATE' in present else 0
    ev+= 6 if 'EXPERT_REPORT' in present else 0
    ev+= 5 if 'COURT_DECISION' in present else 0
    ev+= 4 if 'POLICY' in present else 0
    ev+= 3 if 'PHOTOS' in present else 0
    ev+= 2 if 'DEPOSITION' in present else 0
    # tiering
    competing_eng = sum(1 for t in typed if t[2]=='ENGINEER_REPORT')>=2
    tierA = ('ENGINEER_REPORT' in present and ('DENIAL_OR_COVERAGE_LETTER' in present or 'ESTIMATE' in present or 'COURT_DECISION' in present or competing_eng)) \
            or ('ESTIMATE' in present and ('DENIAL_OR_COVERAGE_LETTER' in present or competing_eng)) \
            or (('ENGINEER_REPORT' in present or 'TECHNICAL_REPORT' in present) and 'COURT_DECISION' in present)
    tierB = (present & {'ENGINEER_REPORT','TECHNICAL_REPORT','DENIAL_OR_COVERAGE_LETTER','ESTIMATE','EXPERT_REPORT'})
    tier = 'A' if tierA else ('B' if tierB else ('C' if present & {'COURT_DECISION','DEPOSITION','POLICY','PHOTOS'} else 'REJECT'))
    if tier=='REJECT':
        resolved[did]='rejected_lowvalue'; save_state(); continue
    # accept -> assign case id, download high-value docs
    cid='CE-CASE-%04d'%state['next_case']; state['next_case']+=1
    cdir=os.path.join(SRCROOT,cid); os.makedirs(cdir,exist_ok=True)
    kept=[]; dln=0
    # download priority: all HV types, plus up to 2 pleadings/photos for context, capped
    for score,folder,stype,x in typed:
        if dln>=HICAP_PER_CASE: break
        if stype in ('PROCEDURAL','OTHER'): continue
        if stype in ('PLEADING','EXHIBIT') and sum(1 for k in kept if k['statement_hint'] in ('PLEADING','EXHIBIT'))>=2: continue
        fd=os.path.join(cdir,folder); os.makedirs(fd,exist_ok=True)
        fn=x['filepath_local'].split('/')[-1]
        dest=os.path.join(fd,fn)
        su='https://storage.courtlistener.com/'+x['filepath_local']
        nb=dl(su,dest)
        if nb<500:
            if os.path.exists(dest): os.remove(dest)
            continue
        sha=hashlib.sha256(open(dest,'rb').read()).hexdigest()
        dln+=1
        kept.append({'document_id':'CE-DOC-%05d'%(sum(len(a['documents']) for a in accepted)+len(kept)+1),
          'case_id':cid,'original_filename':fn,'source_url':su,'local_relative_path':'%s/%s/%s'%(cid,folder,fn),
          'category_folder':folder,'statement_hint':stype,'page_count':x['page_count'],'bytes':nb,'sha256':sha,
          'document_number':x['document_number'],'description':x['description'][:160],'ocr_status':'pending','extraction_status':'pending'})
    if not kept:
        resolved[did]='accepted_but_no_download'; state['next_case']-=1; save_state(); continue
    accepted.append({'case_id':cid,'docket_id':did,'category':c['category'],'caseName':c['caseName'],
      'court':c['court'],'docketNumber':c['docketNumber'],'tier':tier,'evidence_value_score':ev,
      'evidence_types_present':sorted(present),'num_available_docs':len(alldocs),'documents':kept})
    resolved[did]='accepted_'+tier
    print('  ACCEPT %s [%s] tier=%s ev=%d docs=%d/%d | %s'%(cid,c['category'],tier,ev,len(kept),len(alldocs),c['caseName'][:48]),flush=True)
    save_state()
    if len(accepted)%10==0: write_manifests()
write_manifests(); save_state()
tc=collections.Counter(a['tier'] for a in accepted); cc=collections.Counter(a['category'] for a in accepted)
print('='*60); print('ACQUIRE DONE | accepted=%d | tiers=%s | cats=%s | calls=%d'%(len(accepted),dict(tc),dict(cc),state['calls']),flush=True)
