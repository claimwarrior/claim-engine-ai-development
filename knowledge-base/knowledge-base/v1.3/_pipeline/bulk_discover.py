# -*- coding: utf-8 -*-
"""Claim Engine bulk-data case discovery (Stage A). Streams the FREE CourtListener 'dockets' bulk CSV
(S3, CC Public Domain) and filters to property-insurance litigation OFFLINE - zero REST API calls, no
rate limit. Emits ranked candidate dockets (docket_id + pacer_case_id for later RECAP resolution).
Bounded by --max-compressed-MB for a controlled POC; extrapolates full-file numbers honestly.
Discovery info comes from bulk data; only document resolution/download uses the REST API later."""
import sys, os, time, bz2, csv, re, json, urllib.request, concurrent.futures as cf
URL=sys.argv[1]; MAXMB=float(sys.argv[2]); OUTC=sys.argv[3]; OUTM=sys.argv[4]
TMP=OUTC+'.bz2'
UA='ClaimEngine-bulk/1.0'
# ---- parallel-range download of the first MAXMB (bounded POC) ----
def head_size():
    req=urllib.request.Request(URL,method='HEAD',headers={'User-Agent':UA})
    with urllib.request.urlopen(req,timeout=60) as r: return int(r.headers.get('Content-Length','0'))
def get_range(a,b):
    req=urllib.request.Request(URL,headers={'User-Agent':UA,'Range':'bytes=%d-%d'%(a,b)})
    with urllib.request.urlopen(req,timeout=120) as r: return a,r.read()
want=int(MAXMB*1_000_000); CH=5_000_000
t0=time.time()
ranges=[(i,min(i+CH-1,want-1)) for i in range(0,want,CH)]
parts={}
with cf.ThreadPoolExecutor(max_workers=6) as ex:
    for a,data in ex.map(lambda ab:get_range(*ab),ranges): parts[a]=data
with open(TMP,'wb') as f:
    for a in sorted(parts): f.write(parts[a])
dl_s=time.time()-t0; dl_mb=os.path.getsize(TMP)/1e6
print('downloaded %.0f MB in %.1fs (%.2f MB/s, 6x parallel)'%(dl_mb,dl_s,dl_mb/dl_s),flush=True)
# ---- insurance filter ----
NOS_INS=re.compile(r'^\s*110\b|insurance',re.I)
CARRIER=re.compile(r'\b(insurance|mutual|casualty|assurance|underwriters|lloyd|indemnity|fire (and|&) marine|property (and|&) casualty|surplus lines)\b',re.I)
PROP=re.compile(r'\b(roof|hail|wind|storm|hurricane|fire|smoke|water|flood|property damage|dwelling|homeowners?)\b',re.I)
LOSS=[('roof_wind_hail',r'roof|hail|wind|storm|hurricane'),('fire_smoke',r'fire|smoke|soot'),('water_plumbing',r'water|flood|plumb|pipe|leak'),('structural_foundation',r'foundation|structural|collapse'),('commercial_bi',r'business interruption|commercial')]
def loss_of(s):
    for n,p in LOSS:
        if re.search(p,s,re.I): return n
    return 'unknown_needs_documents'
t1=time.time(); rows=0; ins=0; with_pacer=0; cands=[]; seen=set()
try:
    with bz2.open(TMP,'rt',encoding='utf-8',errors='ignore') as fh:
        rd=csv.DictReader(fh)
        for row in rd:
            rows+=1
            nos=row.get('nature_of_suit') or ''; cause=row.get('cause') or ''; name=row.get('case_name') or row.get('case_name_full') or ''
            sig=[]
            if NOS_INS.search(nos): sig.append('NOS_INSURANCE')
            if CARRIER.search(name): sig.append('CARRIER_PARTY')
            if 'insurance' in cause.lower(): sig.append('CAUSE_INSURANCE')
            if not sig: continue
            ins+=1
            pcid=row.get('pacer_case_id') or ''
            if pcid: with_pacer+=1
            did=row.get('id') or ''
            if did in seen: continue
            seen.add(did)
            cands.append({'docket_id':did,'pacer_case_id':pcid,'court':row.get('court_id') or row.get('court') or '','case_name':name[:160],'nature_of_suit':nos[:40],'cause':cause[:60],'date_filed':row.get('date_filed') or '','source':row.get('source') or '','insurance_signals':sig,'property_signal':bool(PROP.search(name)),'likely_loss_type':loss_of(name),'recap_resolvable':bool(pcid)})
except EOFError: pass  # truncated final bz2 block (bounded download) - expected
except Exception as e: print('parse note:',e,flush=True)
proc_s=time.time()-t1
# rank: with-RECAP + property-name + NOS-insurance first
cands.sort(key=lambda c:(-int(c['recap_resolvable']),-int(c['property_signal']),-len(c['insurance_signals'])))
open(OUTC,'w',encoding='utf-8').write('\n'.join(json.dumps(c,ensure_ascii=False) for c in cands))
full_mb=0
try:
    req=urllib.request.Request(URL,method='HEAD',headers={'User-Agent':UA})
    full_mb=int(urllib.request.urlopen(req,timeout=30).headers.get('Content-Length','0'))/1e6
except Exception: pass
metrics={'sample_compressed_MB':round(dl_mb,1),'full_file_compressed_MB':round(full_mb,1),
 'download_MBps_6x':round(dl_mb/dl_s,2),'rows_parsed':rows,'parse_seconds':round(proc_s,1),
 'rows_per_sec':round(rows/max(proc_s,0.1)),'insurance_candidates':ins,'with_pacer_recap_resolvable':with_pacer,
 'insurance_hit_rate_pct':round(100*ins/max(1,rows),2),
 'extrapolated_full_file_rows':round(rows*full_mb/max(dl_mb,1)) if full_mb else None,
 'extrapolated_full_insurance_candidates':round(ins*full_mb/max(dl_mb,1)) if full_mb else None,
 'discovery_api_calls':0}
json.dump(metrics,open(OUTM,'w',encoding='utf-8'),indent=2)
os.remove(TMP)
print('DISCOVERY: parsed %d rows in %.1fs (%d rows/s) | insurance candidates %d (%.2f%%) | RECAP-resolvable %d | API calls 0'%(rows,proc_s,rows/max(proc_s,.1),ins,100*ins/max(1,rows),with_pacer),flush=True)
print('extrapolated full 5.1GB file: ~%s rows, ~%s insurance candidates'%(metrics['extrapolated_full_file_rows'],metrics['extrapolated_full_insurance_candidates']),flush=True)
