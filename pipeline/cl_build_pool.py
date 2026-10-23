import json, sys, os, csv, time, re, subprocess, shutil, urllib.request, collections
POOL=sys.argv[1]; PKG=sys.argv[2]; PBIN=sys.argv[3]; TARGET=int(sys.argv[4]) if len(sys.argv)>4 else 25
os.makedirs(PKG,exist_ok=True); WORK=os.path.join(PKG,'_work'); os.makedirs(WORK,exist_ok=True)
LOG=open(os.path.join(PKG,'_build.log'),'a',encoding='utf-8')
def log(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); LOG.write(s+'\n'); LOG.flush()
def dl(url,dest):
    if os.path.exists(dest) and os.path.getsize(dest)>1000: return True
    req=urllib.request.Request(url,headers={'User-Agent':'ClaimEngine/0.4'})
    for a in range(3):
        try:
            with urllib.request.urlopen(req,timeout=240) as r, open(dest,'wb') as f: f.write(r.read())
            return os.path.getsize(dest)>1000
        except Exception: time.sleep(3)
    return False
def run(args,t=120):
    try:
        r=subprocess.run(args,capture_output=True,timeout=t)
        return (r.stdout or b'').decode('utf-8','ignore')
    except Exception: return ''
def pinfo(p):
    m=re.search(r'Pages:\s+(\d+)',run([os.path.join(PBIN,'pdfinfo'),p])); return int(m.group(1)) if m else 0
def pimages(p): return max(0,len(run([os.path.join(PBIN,'pdfimages'),'-list',p]).splitlines())-2)
def ptext(p,n=3): return run([os.path.join(PBIN,'pdftotext'),'-f','1','-l',str(n),p,'-']) or ''
def slug(s): s=re.sub(r'[^A-Za-z0-9 ]','',s or 'case')[:46].strip().replace(' ','_'); return s or 'case'
PROP=['roof','hail','wind','storm','water','insurance','insured','policy','claim','carrier','adjuster','damage',
      'date of loss','xactimate','forensic','dwelling','premises','restoration','deductible','peril','shingle','stucco','hvac']
CRIM=['united states of america','v. united states','indictment','defendant guilty','verdict as to','sentencing',
      'habeas','controlled substance','docket sheet','immigration','superseding','plea agreement']
CARRIERS=['Axis','State Farm','Allstate','Selective','Liberty Mutual','Nationwide','Travelers','USAA','Farmers','Chubb',
      'Zurich','AmTrust','Auto-Owners','Safepoint','Frontline','Spinnaker','Bankers Standard','Phoenix','Hartford',
      'Progressive','American Family','Homeowners of America','Universal','Scottsdale','Lloyd','Cincinnati','Westfield']
def gate(t):
    low=t.lower(); return (sum(1 for k in PROP if k in low)>=3 and not any(k in low for k in CRIM)), sum(1 for k in PROP if k in low)
def meta(t):
    g=lambda p:(re.search(p,t,re.I).group(1).strip()[:80] if re.search(p,t,re.I) else '')
    car=next((c for c in CARRIERS if re.search(r'\b'+re.escape(c),t,re.I)),'')
    return {'carrier':(car+' Insurance' if car and 'insurance' not in car.lower() else car),
      'claim_no':g(r'claim\s*(?:no\.?|number|#)[:\s]*([A-Za-z0-9-]{4,})'),
      'date_of_loss':g(r'date of loss[:\s]+([A-Za-z0-9,/ ]{6,30})'),
      'pe':g(r'([A-Z][a-z]+\s+[A-Z]?\.?\s*[A-Za-z]+),?\s*P\.?\s*E\.?'),
      'firm':g(r'(EFI Global|Rimkus|Nederveld|Donan|HAAG|Wohlscheid[A-Za-z ]*|[A-Z][A-Za-z]+ (?:Engineering|Forensics|Consulting|Group))')}
rows=list(csv.DictReader(open(POOL,encoding='utf-8',newline='')))
by=collections.OrderedDict()
for r in rows:
    did=r.get('docket_id') or r.get('storage_url')
    by.setdefault(did,{'caseName':r.get('caseName') or '','court':r.get('court'),'docketNumber':r.get('docketNumber'),'docs':[],'best':0})
    by[did]['docs'].append(r); by[did]['best']=max(by[did]['best'],int(r.get('page_count') or 0))
    if r.get('caseName') and not by[did]['caseName']: by[did]['caseName']=r['caseName']
ranked=sorted(by.items(),key=lambda kv:-kv[1]['best'])
log(f'pool rows={len(rows)} dockets={len(by)} target={TARGET}')
manifest=[]; full=0
for did,info in ranked:
    if full>=TARGET: break
    wd=os.path.join(WORK,slug(str(did))); os.makedirs(wd,exist_ok=True)
    saved=[]; imgs=0; combined=(info['caseName'] or '')+' '
    for i,r in enumerate(info['docs']):
        combined+=(r.get('description') or '')+' '   # descriptions carry signal even when PDF is a scan w/ no text
        dest=os.path.join(wd,f"exhibit{i+1}.pdf")
        if dl(r['storage_url'],dest):
            pg=pinfo(dest); im=pimages(dest); imgs+=im; combined+=ptext(dest,3)+' '
            saved.append({'file':os.path.basename(dest),'pages':pg,'images':im,'desc':(r.get('description') or '')[:120]})
    low=combined.lower()
    crim=any(k in low for k in CRIM)
    pterms=sum(1 for k in PROP if k in low)
    carrier_present=any(re.search(r'\b'+re.escape(c),combined,re.I) for c in CARRIERS)
    ok=(not crim) and (pterms>=2 or carrier_present)
    has_rep=any(s['images']>=5 and s['pages']>=4 for s in saved)  # image-bearing report (scans count)
    pt=pterms
    name=info['caseName'] or ('Docket '+str(did))
    if not(ok and has_rep and saved):
        log(f'  skip {name[:30]} prop={pt} report={has_rep}'); shutil.rmtree(wd,ignore_errors=True); continue
    full+=1; md=meta(combined)
    cdir=os.path.join(PKG,f"case{full:02d}_{slug(name)}")
    if os.path.exists(cdir): shutil.rmtree(cdir,ignore_errors=True)
    shutil.move(wd,cdir)
    with open(os.path.join(cdir,'SUMMARY.md'),'w',encoding='utf-8') as f:
        f.write(f"# Case {full}: {name}\n\n- Court: {info['court']}  \n- Docket #: {info['docketNumber']}  \n")
        f.write(f"- Carrier: {md['carrier'] or 'not auto-extracted'}  \n- Claim no.: {md['claim_no'] or 'not auto-extracted'}  \n")
        f.write(f"- Date of loss: {md['date_of_loss'] or 'not auto-extracted'}  \n- Report firm / P.E.: {md['firm'] or '?'} / {md['pe'] or '?'}  \n")
        f.write(f"- Exhibits: {len(saved)} | embedded images (photos/figures): {imgs}  \n\n| File | Pages | Images | Description |\n|---|---:|---:|---|\n")
        for s in saved: f.write(f"| {s['file']} | {s['pages']} | {s['images']} | {s['desc']} |\n")
        f.write("\n**Provenance:** CourtListener/RECAP (free), 2026-10-17. Public filings; third-party reports copyrighted + contain PII — internal reference/training exemplars; de-identify before training; counsel before scaling. This folder holds the filed report/estimate exhibit(s) with embedded photos; other docket filings (complaint, depositions, orders) available as a follow-up.\n")
    manifest.append({'case':full,'name':name,'court':info['court'],'docket':info['docketNumber'],'carrier':md['carrier'],
        'claim_no':md['claim_no'],'date_of_loss':md['date_of_loss'],'folder':os.path.basename(cdir),'docs':len(saved),'images':imgs,'has_report':True})
    json.dump(manifest,open(os.path.join(PKG,'_manifest.json'),'w',encoding='utf-8'),indent=1)
    log(f'[{full}/{TARGET}] {name[:42]} | {len(saved)} exh | {imgs} imgs | {md["carrier"] or "?"}')
shutil.rmtree(WORK,ignore_errors=True); log('DONE clean cases:',full)
