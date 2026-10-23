# -*- coding: utf-8 -*-
"""Stage 3: diversity-aware download+process of the best NEW cases from the Stage-2 pool,
enforcing the target loss-type distribution, then emit the §6 diversity dashboard over all cases."""
import os, sys, re, csv, json, time, subprocess, shutil, collections, urllib.request
POOL=sys.argv[1]; AUDIT=sys.argv[2]; PKG=sys.argv[3]; PBIN=sys.argv[4]; BATCH=int(sys.argv[5]) if len(sys.argv)>5 else 25
WORK=os.path.join(PKG,'_work'); os.makedirs(WORK,exist_ok=True)
def log(*a): print(' '.join(str(x) for x in a),flush=True)
def dl(u,d):
    if os.path.exists(d) and os.path.getsize(d)>1000: return True
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'CE/0.5'}),timeout=240) as r,open(d,'wb') as f: f.write(r.read())
        return os.path.getsize(d)>1000
    except Exception: return False
def run(a,t=180):
    try: return (subprocess.run(a,capture_output=True,timeout=t).stdout or b'').decode('utf-8','ignore')
    except Exception: return ''
def pinfo(p):
    m=re.search(r'Pages:\s+(\d+)',run([os.path.join(PBIN,'pdfinfo'),p])); return int(m.group(1)) if m else 0
def pimages(p):
    ph=0
    for ln in run([os.path.join(PBIN,'pdfimages'),'-list',p]).splitlines()[2:]:
        c=ln.split()
        if len(c)>=5:
            try:
                if int(c[3])>=250 and int(c[4])>=250 and int(c[3])*int(c[4])>=120000: ph+=1
            except: pass
    return ph
def ptext(p,n=4): return run([os.path.join(PBIN,'pdftotext'),'-f','1','-l',str(n),p,'-']) or ''
def slug(s): s=re.sub(r'[^A-Za-z0-9 ]','',s or 'case')[:40].strip().replace(' ','_'); return s or 'case'
PROP=['roof','hail','wind','storm','water','insurance','insured','policy','claim','carrier','adjuster','damage','date of loss','xactimate','forensic','dwelling','premises','restoration','deductible','peril','shingle','fire','smoke','structural','foundation']
CRIM=['united states of america','v. united states','indictment','verdict as to','sentencing','habeas','controlled substance','docket sheet','plea agreement']
CARRIERS=['Axis','State Farm','Allstate','Selective','Liberty Mutual','Nationwide','Travelers','USAA','Farmers','Chubb','Zurich','AmTrust','Auto-Owners','Safepoint','Frontline','Spinnaker','Bankers Standard','Phoenix','Hartford','Progressive','American Family','Homeowners of America','Universal','Scottsdale','Cincinnati','Westfield','FedNat','Heritage','Tower Hill']
CATWORDS={'fire_smoke':['fire','smoke','soot'],'water_plumbing':['water','plumb','pipe','leak','moisture','mold','seepage'],
 'structural_foundation':['foundation','settlement','structural','collapse','framing'],'roof_wind_hail':['roof','hail','wind','shingle','tpo','epdm'],
 'commercial_bi':['commercial','warehouse','retail','office','restaurant','business interruption','multifamily','industrial']}
def classify_cat(text,default):
    low=text.lower(); best=default; score=0
    for cat,ws in CATWORDS.items():
        s=sum(low.count(w) for w in ws)
        if s>score: score=s; best=cat
    return best
def proptype(text):
    low=text.lower()
    if any(w in low for w in ['commercial','warehouse','retail','office','restaurant','multifamily','apartment','industrial','strip mall','shopping']): return 'commercial'
    if any(w in low for w in ['residence','residential','single-family','single family','homeowner','dwelling','home ']): return 'residential'
    return 'unknown'
def dispute(text):
    low=text.lower(); ds=[]
    if 'denial' in low or 'denied' in low: ds.append('denial')
    if 'underpaid' in low or 'underpayment' in low: ds.append('underpayment')
    if 'appraisal' in low: ds.append('appraisal')
    if 'motion to exclude' in low or 'daubert' in low: ds.append('expert_challenge')
    if 'summary judgment' in low: ds.append('summary_judgment')
    if 'wear and tear' in low or 'deterioration' in low or 'pre-exist' in low or 'cosmetic' in low: ds.append('causation_exclusion')
    if 'repair' in low and 'replace' in low: ds.append('repair_vs_replace')
    return ds or ['scope_dispute']
def meta(t):
    g=lambda p:(re.search(p,t,re.I).group(1).strip()[:80] if re.search(p,t,re.I) else '')
    car=next((c for c in CARRIERS if re.search(r'\b'+re.escape(c),t,re.I)),'')
    return {'carrier':(car+(' Insurance' if 'insurance' not in car.lower() else '')) if car else '',
      'firm':g(r'(EFI Global|Rimkus|Nederveld|Donan|HAAG|Wohlscheid[A-Za-z ]*|Mistras|ProNet|DeFacto[A-Za-z ]*|[A-Z][A-Za-z]+ (?:Engineering|Forensics|Consulting|Group))'),
      'date_of_loss':g(r'date of loss[:\s]+([A-Za-z0-9,/ ]{6,30})')}

# existing 13: categorize from audit peril terms
audit=json.load(open(AUDIT,encoding='utf-8'))
existing=[]
for c in audit:
    pt=c.get('peril_terms',[]); low=' '.join(pt)
    cat='roof_wind_hail'
    if any(w in low for w in ['fire','smoke']): cat='fire_smoke'
    elif any(w in low for w in ['water','flood']): cat='water_plumbing'
    elif 'structural' in low: cat='structural_foundation'
    existing.append({'case':c['folder'],'category':cat,'court':'','carrier':c.get('carrier'),'photos':c['photos'],
      'property_type':'unknown','dispute':[],'has_report':c['signals']['engineer'],'has_estimate':c['signals']['estimate'],
      'has_photos':c['photos']>0,'has_judicial':c['signals']['judicial'],'source':'stage1'})

# target distribution (per 500) -> combined target for 13+BATCH cases
TARGET={'roof_wind_hail':125,'fire_smoke':100,'water_plumbing':100,'structural_foundation':50,'commercial_bi':50,'other_losses':50,'cross_loss_legal':25}
tot=sum(TARGET.values()); combined=len(existing)+BATCH
want={k:round(v/tot*combined) for k,v in TARGET.items()}
have=collections.Counter(e['category'] for e in existing)
need={k:max(0,want.get(k,0)-have.get(k,0)) for k in TARGET}  # per-category deficit to fill this batch
log('existing by cat:',dict(have)); log('combined want:',want); log('batch need (deficit):',need)

# load pool grouped by docket
rows=list(csv.DictReader(open(POOL,encoding='utf-8',newline='')))
by=collections.OrderedDict()
for r in rows:
    did=r.get('docket_id') or r.get('storage_url')
    by.setdefault(did,{'category':r.get('category'),'caseName':r.get('caseName') or '','court':r.get('court'),'docketNumber':r.get('docketNumber'),'docs':[],'best':0})
    by[did]['docs'].append(r); by[did]['best']=max(by[did]['best'],int(r.get('page_count') or 0))
# order dockets to prioritize categories with highest deficit
def deficit_rank(kv):
    cat=kv[1]['category']; return (-need.get(cat,0), -kv[1]['best'])
dockets=sorted(by.items(),key=deficit_rank)

taken=collections.Counter(); new=[]; idx=len(existing)
cap={k:need.get(k,0) for k in TARGET}  # fill deficits first
overflow_allow=BATCH-sum(cap.values())  # remaining slots distributed to any category
for did,info in dockets:
    if len(new)>=BATCH: break
    cat=info['category'] or 'roof_wind_hail'
    # enforce: fill deficit categories first; allow overflow only after
    if taken[cat]>=cap.get(cat,0) and sum(max(0,taken[k]-cap.get(k,0)) for k in taken)>=overflow_allow:
        continue
    wd=os.path.join(WORK,slug(str(did))); os.makedirs(wd,exist_ok=True)
    saved=[]; imgs=0; combined_t=(info['caseName'] or '')+' '
    for i,r in enumerate(info['docs']):
        combined_t+=(r.get('description') or '')+' '; dest=os.path.join(wd,f"exhibit{i+1}.pdf")
        if dl(r['storage_url'],dest):
            pg=pinfo(dest); im=pimages(dest); imgs+=im; combined_t+=ptext(dest,4)+' '
            saved.append({'file':os.path.basename(dest),'pages':pg,'images':im,'desc':(r.get('description') or '')[:120]})
    low=combined_t.lower()
    ok=(not any(k in low for k in CRIM)) and (sum(1 for k in PROP if k in low)>=2 or any(re.search(r'\b'+re.escape(c),combined_t,re.I) for c in CARRIERS))
    has_rep=any(s['images']>=5 and s['pages']>=4 for s in saved)
    name=info['caseName'] or ('Docket '+str(did))
    if not(ok and has_rep and saved): shutil.rmtree(wd,ignore_errors=True); continue
    rcat=classify_cat(combined_t,cat); md=meta(combined_t[:9000])
    idx+=1; cdir=os.path.join(PKG,f"case{idx:02d}_{slug(name)}")
    if os.path.exists(cdir): shutil.rmtree(cdir,ignore_errors=True)
    shutil.move(wd,cdir)
    pt=proptype(combined_t); disp=dispute(combined_t)
    rec={'case':idx,'folder':os.path.basename(cdir),'name':name,'court':info['court'],'docket':info['docketNumber'],
      'category':rcat,'secondary_tags':[c for c in CATWORDS if any(w in low for w in CATWORDS[c]) and c!=rcat],
      'property_type':pt,'dispute':disp,'carrier':md['carrier'],'firm':md['firm'],'date_of_loss':md['date_of_loss'],
      'docs':len(saved),'images':imgs,'has_report':True,'has_estimate':('estimate' in low or 'xactimate' in low or 'appraisal' in low),
      'has_photos':imgs>0,'has_judicial':('ordered' in low or 'court finds' in low or 'summary judgment' in low),
      'outcome':'unresolved_in_free_docs','source':'stage2'}
    with open(os.path.join(cdir,'SUMMARY.md'),'w',encoding='utf-8') as f:
        f.write(f"# Case {idx}: {name}\n\n- Primary category: **{rcat}**  \n- Secondary tags: {', '.join(rec['secondary_tags']) or '—'}  \n")
        f.write(f"- Property type: {pt}  \n- Court/jurisdiction: {info['court']}  \n- Carrier: {md['carrier'] or 'not auto-extracted'}  \n")
        f.write(f"- Report firm: {md['firm'] or '?'}  \n- Dispute type(s): {', '.join(disp)}  \n- Outcome: unresolved in free docs (filing-level evidence; not a judicial finding)  \n")
        f.write(f"- Exhibits: {len(saved)} | embedded images: {imgs}  \n\n| File | Pages | Images | Description |\n|---|---:|---:|---|\n")
        for s in saved: f.write(f"| {s['file']} | {s['pages']} | {s['images']} | {s['desc']} |\n")
        f.write("\n**Provenance:** CourtListener/RECAP (free), 2026-10-17. Public filings; third-party reports copyrighted + contain PII — internal reference/training exemplars; de-identify before training; counsel before scaling. Outcome NOT inferred from a filed motion.\n")
    new.append(rec); taken[rcat]+=1
    json.dump(new,open(os.path.join(PKG,'_stage2_manifest.json'),'w',encoding='utf-8'),indent=1)
    log(f'[{len(new)}/{BATCH}] {rcat} | {name[:34]} | {pt} | {len(saved)} exh {imgs} img | {md["carrier"] or "?"}')
shutil.rmtree(WORK,ignore_errors=True)

# ---- §6 DIVERSITY DASHBOARD over all cases ----
allc=existing+[{'category':r['category'],'court':r['court'],'carrier':r['carrier'],'property_type':r['property_type'],
  'dispute':r['dispute'],'has_report':r['has_report'],'has_estimate':r['has_estimate'],'has_photos':r['has_photos'],
  'has_judicial':r['has_judicial'],'outcome':r.get('outcome'),'source':'stage2'} for r in new]
def tally(key): return dict(collections.Counter((c.get(key) or 'unknown') for c in allc))
jur=dict(collections.Counter((c.get('court') or 'unknown')[:30] for c in allc))
disp=collections.Counter(d for c in allc for d in (c.get('dispute') or ['unknown']))
md=[]
md.append(f"# Claim Engine — Litigation Diversity Dashboard\n\n**Total cases:** {len(allc)} (existing {len(existing)} + new {len(new)}) · {__import__('datetime').date.today()}\n")
md.append("## By primary loss type (vs 500-target share)\n\n| Category | Cases | Target share | Target @500 |\n|---|---:|---:|---:|")
for k in TARGET:
    md.append(f"| {k} | {sum(1 for c in allc if c['category']==k)} | {round(TARGET[k]/tot*100)}% | {TARGET[k]} |")
md.append("\n## By property type\n\n| Type | Cases |\n|---|---:|")
for k,v in tally('property_type').items(): md.append(f"| {k} | {v} |")
md.append("\n## By dispute type\n\n| Dispute | Cases |\n|---|---:|")
for k,v in disp.most_common(): md.append(f"| {k} | {v} |")
md.append("\n## Evidence coverage\n\n| Has… | Cases |\n|---|---:|")
md.append(f"| engineering/forensic report | {sum(1 for c in allc if c['has_report'])} |")
md.append(f"| damage photos (approx) | {sum(1 for c in allc if c['has_photos'])} |")
md.append(f"| estimate/appraisal | {sum(1 for c in allc if c['has_estimate'])} |")
md.append(f"| judicial reasoning (in free docs) | {sum(1 for c in allc if c['has_judicial'])} |")
md.append("\n## By jurisdiction (court)\n\n| Court | Cases |\n|---|---:|")
for k,v in sorted(jur.items(),key=lambda x:-x[1])[:15]: md.append(f"| {k} | {v} |")
md.append("\n## Outcome\n\n| Outcome | Cases |\n|---|---:|")
for k,v in tally('outcome').items(): md.append(f"| {k} | {v} |")
und=[k for k in TARGET if sum(1 for c in allc if c['category']==k) < want.get(k,0)]
md.append(f"\n## Underrepresented → prioritize next batch\n{', '.join(und) or 'balanced'}\n")
md.append("\n_Honest notes: outcomes are NOT inferred from filed motions; photo counts are embedded-raster approximations (mix of damage photos + report graphics); judicial-reasoning flag reflects only what is in the FREE docs pulled (opinions/orders may be PACER-gated)._\n")
open(os.path.join(PKG,'DIVERSITY_DASHBOARD.md'),'w',encoding='utf-8').write('\n'.join(md))
log('\nDASHBOARD written. new cases:',len(new),'| by cat:',dict(taken))
