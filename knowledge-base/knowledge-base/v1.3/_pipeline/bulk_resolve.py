# -*- coding: utf-8 -*-
"""Stage B/C bridge: bulk-discovered insurance candidates -> ONE REST call each (recap-documents list)
-> engineer-biased high-value filter -> concurrent download of high-value PDFs. This is Pipeline B
end-to-end. It spends REST calls ONLY on resolution (not discovery), so API-calls-per-accepted-case
collapses from ~50 (search-based) toward ~1-4. Paced >=15s/call to respect the 1000/day rolling cap.
Reuses the existing accepted-case schema so downstream read/extract/intelligence stages are unchanged."""
import json, os, sys, time, re, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from downloader import Downloader
TOK=open(sys.argv[1],encoding='utf-8').read().strip()
BASE=sys.argv[2]; CAND=sys.argv[3]; DEDUP=set(x.strip() for x in open(sys.argv[4],encoding='utf-8') if x.strip())
N=int(sys.argv[5]) if len(sys.argv)>5 else 15
MAXRES=int(sys.argv[6]) if len(sys.argv)>6 else 10**9   # cap total resolves (bounded benchmark)
UA='ClaimEngine-bulk/1.0'; _last=[0.0]
def throttle(g=15.0):
    d=time.time()-_last[0]
    if d<g: time.sleep(g-d)
    _last[0]=time.time()
def call(url):
    throttle(); req=urllib.request.Request(url,headers={'Authorization':'Token '+TOK,'User-Agent':UA})
    for a in range(6):
        try:
            with urllib.request.urlopen(req,timeout=90) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==429: w=int(e.headers.get('Retry-After','30') or 30); print('  429 wait',min(w,60),flush=True); time.sleep(min(w,60)); continue
            if e.code in (500,502,503,504): print('  %d retry'%e.code,flush=True); time.sleep(5+3*a); continue
            raise
        except Exception:
            if a==5: raise
            time.sleep(4)
def doctype(desc):
    d=(desc or '').lower()
    if re.search(r'denial|declin|coverage (determination|decision)|reservation of rights',d): return ('carrier','DENIAL',9)
    if re.search(r'engineer|forensic|haag|cause and origin|structural (eval|analysis)|geotechnical',d): return ('engineering','ENGINEER_REPORT',10)
    if re.search(r'industrial hygien|fire investigat|roofing report|plumbing report|consultant report|inspection report',d): return ('engineering','TECHNICAL_REPORT',8)
    if re.search(r'estimate|xactimate|scope of (repair|work)|appraisal award',d): return ('estimates','ESTIMATE',8)
    if re.search(r'expert (report|declaration|witness)|affidavit of|declaration of [a-z]',d): return ('expert','EXPERT_REPORT',7)
    if re.search(r'deposition',d): return ('litigation','DEPOSITION',5)
    if re.search(r'polic(y|ies)|endorsement|declarations page',d): return ('policy','POLICY',6)
    if re.search(r'photo|photograph|\bfigures?\b',d): return ('photos','PHOTOS',4)
    if re.search(r'findings of fact|conclusions of law|opinion|memorandum|summary judgment|judgment',d): return ('court','COURT_DECISION',7)
    if re.search(r'complaint|petition|answer',d): return ('litigation','PLEADING',2)
    return ('litigation','OTHER',1)
cands=[json.loads(l) for l in open(CAND,encoding='utf-8')]
cands=[c for c in cands if c.get('recap_resolvable') and str(c['docket_id']) not in DEDUP]
SRCROOT=os.path.join(BASE,'source_documents'); os.makedirs(SRCROOT,exist_ok=True)
state=json.load(open(os.path.join(BASE,'_acquire_state.json'),encoding='utf-8')) if os.path.exists(os.path.join(BASE,'_acquire_state.json')) else {'accepted':[],'next_case':1}
accepted=state.get('accepted',[]); nextc=state.get('next_case',1)
dl=Downloader(workers=8, manifest_path=os.path.join(BASE,'_dl_manifest.jsonl'))
DOCS='https://www.courtlistener.com/api/rest/v4/recap-documents/'
api_calls=0; resolved=0; acc=0; dl_total=0; t0=time.time()
newacc=[]
def write_metrics():
    m={'candidates_available':len(cands),'resolved':resolved,'accepted':acc,'api_calls':api_calls,'api_calls_per_accepted':round(api_calls/max(1,acc),2),'accept_rate_pct':round(100*acc/max(1,resolved),1),'docs_downloaded':dl_total,'elapsed_s':round(time.time()-t0,1)}
    json.dump(m,open(os.path.join(BASE,'bulk','resolve_metrics.json'),'w',encoding='utf-8'),indent=2)
for c in cands:
    if acc>=N or resolved>=MAXRES: break
    did=str(c['docket_id'])
    d=call(DOCS+'?'+urllib.parse.urlencode({'docket_entry__docket':did,'is_available':'true','page_size':60})); api_calls+=1; resolved+=1
    docs=[x for x in (d.get('results') or []) if x.get('is_available') and x.get('filepath_local')]
    typed=sorted([(doctype(x.get('description'))[2],doctype(x.get('description'))[1],doctype(x.get('description'))[0],x) for x in docs],key=lambda t:-t[0])
    present=set(t[1] for t in typed)
    comp=sum(1 for t in typed if t[1]=='ENGINEER_REPORT')>=2
    tierA=('ENGINEER_REPORT' in present and (present&{'DENIAL','ESTIMATE','COURT_DECISION'} or comp)) or ('ESTIMATE' in present and ('DENIAL' in present or comp))
    tierB=bool(present&{'ENGINEER_REPORT','TECHNICAL_REPORT','DENIAL','ESTIMATE','EXPERT_REPORT'})
    tier='A' if tierA else ('B' if tierB else ('C' if present&{'COURT_DECISION','POLICY','PHOTOS','DEPOSITION'} else 'REJECT'))
    os.makedirs(os.path.join(BASE,'bulk'),exist_ok=True)
    if resolved%5==0: write_metrics()
    if tier=='REJECT' or not docs:
        print('  reject docket=%s docs=%d hv=%s'%(did,len(docs),sorted(present)),flush=True); continue
    cid='CE-CASE-%04d'%nextc; nextc+=1; cdir=os.path.join(SRCROOT,cid)
    pairs=[]; keep=[]
    for score,stype,folder,x in typed[:14]:
        if stype in ('OTHER',): continue
        fn=x['filepath_local'].split('/')[-1]; dest=os.path.join(cdir,folder,fn)
        pairs.append(('https://storage.courtlistener.com/'+x['filepath_local'],dest)); keep.append((folder,stype,fn,x,dest))
    res=dl.fetch_many(pairs); dl_total+=res['downloaded']
    docsmeta=[]
    for (folder,stype,fn,x,dest) in keep:
        if not os.path.exists(dest): continue
        import hashlib
        docsmeta.append({'document_id':'CE-DOC-%05d'%(sum(len(a['documents']) for a in accepted)+len(newacc)*20+len(docsmeta)+1),'case_id':cid,'original_filename':fn,'source_url':'https://storage.courtlistener.com/'+x['filepath_local'],'local_relative_path':'%s/%s/%s'%(cid,folder,fn),'category_folder':folder,'statement_hint':stype,'page_count':x.get('page_count') or 0,'bytes':os.path.getsize(dest),'sha256':hashlib.sha256(open(dest,'rb').read()).hexdigest(),'description':(x.get('description') or '')[:160],'ocr_status':'pending','extraction_status':'pending'})
    if not docsmeta: nextc-=1; continue
    rec={'case_id':cid,'docket_id':did,'pacer_case_id':c.get('pacer_case_id'),'category':c.get('likely_loss_type','unknown_needs_documents'),'caseName':c.get('case_name',''),'court':c.get('court',''),'tier':tier,'evidence_value_score':sum(t[0] for t in typed[:6]),'evidence_types_present':sorted(present),'num_available_docs':len(docs),'discovery':'bulk_data','documents':docsmeta}
    newacc.append(rec); acc+=1
    print('  ACCEPT %s [%s] tier=%s docs=%d/%d | %s'%(cid,rec['category'],tier,len(docsmeta),len(docs),c.get('case_name','')[:40]),flush=True)
dt=time.time()-t0
accepted.extend(newacc); state['accepted']=accepted; state['next_case']=nextc
json.dump(state,open(os.path.join(BASE,'_acquire_state.json'),'w',encoding='utf-8'))
# refresh manifests
docs=[]; mp=[]
for a in accepted:
    for d2 in a['documents']: docs.append(d2); mp.append({'document_id':d2['document_id'],'case_id':a['case_id'],'original_filename':d2['original_filename'],'local_relative_path':d2['local_relative_path'],'proposition_ids':[]})
open(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in docs))
open(os.path.join(BASE,'ACCEPTED_CASES.jsonl'),'w',encoding='utf-8').write('\n'.join(json.dumps({k:v for k,v in a.items() if k!='documents'}|{'num_documents':len(a['documents'])},ensure_ascii=False) for a in accepted))
m={'candidates_available':len(cands),'resolved':resolved,'accepted':acc,'api_calls':api_calls,'api_calls_per_accepted':round(api_calls/max(1,acc),2),'accept_rate_pct':round(100*acc/max(1,resolved),1),'docs_downloaded':dl_total,'elapsed_s':round(dt,1)}
json.dump(m,open(os.path.join(BASE,'bulk','resolve_metrics.json'),'w',encoding='utf-8'),indent=2)
print('RESOLVE DONE | resolved %d -> accepted %d | API calls %d (%.2f/accepted) | accept %.0f%% | docs %d'%(resolved,acc,api_calls,api_calls/max(1,acc),100*acc/max(1,resolved),dl_total),flush=True)
