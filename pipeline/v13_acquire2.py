# -*- coding: utf-8 -*-
"""v1.3 acquirer v2 - ENGINEER-REPORT-BIASED (continuation-rule adjustment after the pilot).
Two changes from v1 that target the pilot's weakness (15% engineering / 0% competing-technical):
 1) Engineer/forensic/competing-report-forward query set.
 2) Stage-1 gate: a docket is QUEUED ONLY IF the search already surfaced an is_available high-value
    document (engineer/forensic/denial/estimate/expert) for it - so we stop wasting docket-list calls on
    the empty/non-prop dockets that were 442 of 445 pilot rejects. Candidates ranked by confirmed HV docs.
Shares _acquire_state.json with v1 (keeps the 20 accepted + resolved + next_case; only adds candidates).
Free RECAP only; $0. Resumable."""
import json, os, sys, time, re, urllib.request, urllib.parse, collections, hashlib
TOK=open(sys.argv[1],encoding='utf-8').read().strip()
BASE=sys.argv[2]
DEDUP=set(x.strip() for x in open(sys.argv[3],encoding='utf-8') if x.strip())
TARGET_ACCEPT=int(sys.argv[4]) if len(sys.argv)>4 else 100
HARVEST_PAGES=int(sys.argv[5]) if len(sys.argv)>5 else 5
UA='ClaimEngine-research/1.3'
SRCROOT=os.path.join(BASE,'source_documents'); os.makedirs(SRCROOT,exist_ok=True)
STATE=os.path.join(BASE,'_acquire_state.json')
_last=[0.0]
def _throttle(min_gap=15.0):   # stay under 250/hour (and 20/min); min 15s between ANY two API calls
    dt=time.time()-_last[0]
    if dt<min_gap: time.sleep(min_gap-dt)
    _last[0]=time.time()
def call(url):
    _throttle()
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
# engineer/forensic/competing-report-forward queries
Q=[('roof_wind_hail','roof hail wind insurance forensic engineering report opinion'),('roof_wind_hail','roof damage HAAG engineer report insurance causation'),
 ('roof_wind_hail','competing engineering reports roof hail wind insurance'),('roof_wind_hail','roof insurance engineer report wear tear versus storm'),
 ('water_plumbing','water damage forensic engineer report insurance causation duration'),('water_plumbing','plumbing failure engineer report insurance long-term seepage'),
 ('water_plumbing','water loss competing expert engineering reports insurance'),
 ('fire_smoke','fire cause and origin investigator report insurance'),('fire_smoke','smoke soot industrial hygienist report insurance contamination'),
 ('fire_smoke','fire damage forensic engineer report competing experts insurance'),
 ('structural_foundation','foundation settlement forensic structural engineer report insurance'),('structural_foundation','differential movement geotechnical engineer report insurance'),
 ('structural_foundation','structural engineer report insurance competing causation'),
 ('commercial_bi','commercial property forensic engineer report insurance causation'),('commercial_bi','business interruption forensic accounting report insurance period restoration'),
 ('commercial_bi','competing forensic accounting reports business interruption insurance'),
 ('other_losses','lightning surge forensic engineer report insurance'),('other_losses','windstorm forensic engineer report insurance causation'),]
HVDESC=re.compile(r'engineer|forensic|haag|cause and origin|origin and cause|industrial hygien|denial|coverage (determination|decision)|reservation of rights|estimate|xactimate|appraisal award|expert (report|declaration|witness)|structural (eval|analysis)|geotechnical|fire investigat|consultant report|building consultant',re.I)
def doctype(desc):
    d=(desc or '').lower()
    if re.search(r'denial|declin|coverage (determination|decision|position)|reservation of rights|disclaim',d): return ('carrier','DENIAL_OR_COVERAGE_LETTER',9)
    if re.search(r'engineer|forensic|haag|cause and origin|origin and cause|structural (eval|analysis)|geotechnical',d): return ('engineering','ENGINEER_REPORT',10)
    if re.search(r'industrial hygien|fire investigat|roofing report|plumbing report|building consultant|consultant report|inspection report',d): return ('engineering','TECHNICAL_REPORT',8)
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
NEG=('dylann','criminal','psychiatr','sentenc','indictment','habeas','immigration','patent','trademark','controlled substance','plea agreement','securities fraud','antitrust','erisa benefit','opioid')
PROP=re.compile(r'\b(roof|hail|wind|storm|hurricane|fire|smoke|soot|water|flood|plumb|pipe|leak|mold|foundation|settlement|structural|property damage|dwelling|first.?party|windstorm|tornado|lightning)\b',re.I)
HICAP=14
state=json.load(open(STATE,encoding='utf-8')) if os.path.exists(STATE) else {'resolved_dockets':{}, 'accepted':[], 'next_case':1, 'calls':0, 'candidates':{}}
resolved=state['resolved_dockets']; accepted=state['accepted']; cand=state['candidates']
def save_state(): json.dump(state,open(STATE,'w',encoding='utf-8'))
def write_manifests():
    docs=[]; mp=[]
    for a in accepted:
        for dd in a['documents']: docs.append(dd); mp.append({'document_id':dd['document_id'],'case_id':a['case_id'],'original_filename':dd['original_filename'],'local_relative_path':dd['local_relative_path'],'proposition_ids':[]})
    open(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in docs))
    open(os.path.join(BASE,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in mp))
    open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps({k:v for k,v in a.items() if k!='documents'}|{'num_documents':len(a['documents'])},ensure_ascii=False) for a in accepted))
SEARCH='https://www.courtlistener.com/api/rest/v4/search/'; DOCS='https://www.courtlistener.com/api/rest/v4/recap-documents/'
print('v2 STAGE1 engineer-biased | dedup=%d | accepted=%d | existing candidates=%d'%(len(DEDUP),len(accepted),len(cand)),flush=True)
for cat,q in Q:
    if len(accepted)>=TARGET_ACCEPT: break
    url=SEARCH+'?'+urllib.parse.urlencode({'q':q,'type':'rd','page_size':40,'order_by':'score desc'})
    page=0
    while url and page<HARVEST_PAGES:
        try: code,d=call(url); state['calls']+=1
        except Exception as e: print('  harvest stop',q[:28],e,flush=True); break
        page+=1; add=0
        for r in (d.get('results') or []):
            did=str(r.get('docket_id') or '')
            if not did or did in DEDUP: continue
            avail=bool(r.get('is_available') and r.get('filepath_local'))
            desc=r.get('description') or ''
            # GATE: only queue dockets with a confirmed available high-value doc
            if not (avail and HVDESC.search(desc)): continue
            c=cand.setdefault(did,{'docket_id':did,'category':cat,'caseName':r.get('caseName') or '','court':r.get('court') or '','docketNumber':r.get('docketNumber') or '','confirmed_hv':[]})
            c['confirmed_hv'].append(doctype(desc)[1]); add+=1
        print('  [%s] "%s" p%d +%d cand=%d (calls=%d)'%(cat,q[:26],page,add,len(cand),state['calls']),flush=True)
        url=d.get('next'); save_state(); time.sleep(11)
print('v2 STAGE1 done | candidate dockets w/ confirmed HV doc=%d'%len(cand),flush=True)
HV={'ENGINEER_REPORT','TECHNICAL_REPORT','DENIAL_OR_COVERAGE_LETTER','ESTIMATE','EXPERT_REPORT'}
ranked=sorted(cand.values(), key=lambda c:(-sum(1 for h in c.get('confirmed_hv',[]) if h in HV), -len(c.get('confirmed_hv',[]))))
for c in ranked:
    if len(accepted)>=TARGET_ACCEPT: break
    did=c['docket_id']
    if did in resolved: continue
    url=DOCS+'?'+urllib.parse.urlencode({'docket_entry__docket':did,'is_available':'true','page_size':60}); alldocs=[]; pg=0
    while url and pg<3:
        try: code,d=call(url); state['calls']+=1
        except Exception as e: print('  doc-list stop',did,e,flush=True); break
        pg+=1
        for r in (d.get('results') or []):
            if r.get('is_available') and r.get('filepath_local'): alldocs.append({'document_number':r.get('document_number'),'description':r.get('description') or '','page_count':r.get('page_count') or 0,'filepath_local':r.get('filepath_local')})
        url=d.get('next'); time.sleep(7)
    resolved[did]=len(alldocs); descs=[x['description'] for x in alldocs]
    ctx=(c['caseName']+' '+' '.join(descs)).lower()
    if not alldocs or any(nn in ctx for nn in NEG) or not PROP.search(ctx): resolved[did]='rejected_nonprop_or_empty'; save_state(); continue
    typed=sorted([(doctype(x['description'])[2],)+doctype(x['description'])[:2][::-1]+(x,) for x in alldocs], key=lambda t:-t[0])
    # typed rows: (score, stype, folder, x)  -- rebuild cleanly:
    typed=[]
    for x in alldocs:
        folder,stype,score=doctype(x['description']); typed.append((score,stype,folder,x))
    typed.sort(key=lambda t:-t[0]); present=set(t[1] for t in typed)
    competing_eng=sum(1 for t in typed if t[1]=='ENGINEER_REPORT')>=2
    tierA=('ENGINEER_REPORT' in present and ('DENIAL_OR_COVERAGE_LETTER' in present or 'ESTIMATE' in present or 'COURT_DECISION' in present or competing_eng)) or ('ESTIMATE' in present and ('DENIAL_OR_COVERAGE_LETTER' in present or competing_eng)) or (('ENGINEER_REPORT' in present or 'TECHNICAL_REPORT' in present) and 'COURT_DECISION' in present)
    tierB=bool(present & {'ENGINEER_REPORT','TECHNICAL_REPORT','DENIAL_OR_COVERAGE_LETTER','ESTIMATE','EXPERT_REPORT'})
    tier='A' if tierA else ('B' if tierB else ('C' if present & {'COURT_DECISION','DEPOSITION','POLICY','PHOTOS'} else 'REJECT'))
    if tier=='REJECT': resolved[did]='rejected_lowvalue'; save_state(); continue
    ev=sum(w for k,w in [('ENGINEER_REPORT',10),('TECHNICAL_REPORT',6),('DENIAL_OR_COVERAGE_LETTER',8),('ESTIMATE',7),('EXPERT_REPORT',6),('COURT_DECISION',5),('POLICY',4),('PHOTOS',3),('DEPOSITION',2)] if k in present)
    cid='CE-CASE-%04d'%state['next_case']; state['next_case']+=1; cdir=os.path.join(SRCROOT,cid); os.makedirs(cdir,exist_ok=True)
    kept=[]; dln=0
    for score,stype,folder,x in typed:
        if dln>=HICAP: break
        if stype in ('PROCEDURAL','OTHER'): continue
        if stype in ('PLEADING','EXHIBIT') and sum(1 for k in kept if k['statement_hint'] in ('PLEADING','EXHIBIT'))>=2: continue
        fd=os.path.join(cdir,folder); os.makedirs(fd,exist_ok=True); fn=x['filepath_local'].split('/')[-1]; dest=os.path.join(fd,fn)
        nb=dl('https://storage.courtlistener.com/'+x['filepath_local'],dest)
        if nb<500:
            if os.path.exists(dest): os.remove(dest)
            continue
        kept.append({'document_id':'CE-DOC-%05d'%(sum(len(a['documents']) for a in accepted)+len(kept)+1),'case_id':cid,'original_filename':fn,'source_url':'https://storage.courtlistener.com/'+x['filepath_local'],'local_relative_path':'%s/%s/%s'%(cid,folder,fn),'category_folder':folder,'statement_hint':stype,'page_count':x['page_count'],'bytes':nb,'sha256':hashlib.sha256(open(dest,'rb').read()).hexdigest(),'document_number':x['document_number'],'description':x['description'][:160],'ocr_status':'pending','extraction_status':'pending'}); dln+=1
    if not kept: resolved[did]='accepted_but_no_download'; state['next_case']-=1; save_state(); continue
    accepted.append({'case_id':cid,'docket_id':did,'category':c['category'],'caseName':c['caseName'],'court':c['court'],'docketNumber':c['docketNumber'],'tier':tier,'evidence_value_score':ev,'evidence_types_present':sorted(present),'num_available_docs':len(alldocs),'documents':kept})
    resolved[did]='accepted_'+tier
    print('  ACCEPT %s [%s] tier=%s ev=%d docs=%d/%d'%(cid,c['category'],tier,ev,len(kept),len(alldocs)),flush=True)
    save_state()
    if len(accepted)%10==0: write_manifests()
write_manifests(); save_state()
tc=collections.Counter(a['tier'] for a in accepted)
print('='*60); print('ACQUIRE v2 DONE | accepted=%d | tiers=%s | calls=%d'%(len(accepted),dict(tc),state['calls']),flush=True)
