# -*- coding: utf-8 -*-
"""Bounded, paced CourtListener benchmark for the scalability assessment. Measures per-stage latency:
search, docket-document-list, and download throughput; and the engineer-biased 'confirmed-high-value'
accept rate vs the old description-only approach. Small (~15 API calls, >=15s apart => safe under the
1000/day rolling cap). Downloads hit free static storage and do NOT count against the API quota."""
import json, os, sys, time, re, urllib.request, urllib.parse
TOK=open(sys.argv[1],encoding='utf-8').read().strip(); OUT=sys.argv[2]
UA='ClaimEngine-bench/1.3'; _last=[0.0]
def throttle(g=15.0):
    d=time.time()-_last[0]
    if d<g: time.sleep(g-d)
    _last[0]=time.time()
def call(url):
    throttle(); req=urllib.request.Request(url,headers={'Authorization':'Token '+TOK,'User-Agent':UA})
    t=time.time()
    with urllib.request.urlopen(req,timeout=90) as r: d=json.load(r)
    return time.time()-t, d
HVDESC=re.compile(r'engineer|forensic|haag|cause and origin|industrial hygien|denial|coverage (determination|decision)|reservation of rights|estimate|xactimate|appraisal award|expert (report|declaration)|structural (eval|analysis)|geotechnical',re.I)
SEARCH='https://www.courtlistener.com/api/rest/v4/search/'; DOCS='https://www.courtlistener.com/api/rest/v4/recap-documents/'
M={'search_calls':[],'list_calls':[],'downloads':[],'candidates_all':0,'candidates_confirmed_hv':0,'resolved':0,'accepted':0}
queries=[('roof_wind_hail','roof hail wind insurance forensic engineering report'),('water_plumbing','water damage forensic engineer report insurance'),('fire_smoke','fire cause origin insurance expert report')]
cand=[]
for cat,q in queries:
    url=SEARCH+'?'+urllib.parse.urlencode({'q':q,'type':'rd','page_size':40,'order_by':'score desc'})
    lat,d=call(url); M['search_calls'].append(round(lat,2))
    for r in (d.get('results') or []):
        did=r.get('docket_id');
        if not did: continue
        M['candidates_all']+=1
        avail=bool(r.get('is_available') and r.get('filepath_local')); desc=r.get('description') or ''
        if avail and HVDESC.search(desc):
            M['candidates_confirmed_hv']+=1; cand.append((str(did),cat))
    print('search "%s" %.2fs -> cand_all=%d cand_hv=%d'%(q[:24],lat,M['candidates_all'],M['candidates_confirmed_hv']),flush=True)
seen=set()
for did,cat in cand:
    if did in seen or len(seen)>=8: continue
    seen.add(did)
    lat,d=call(DOCS+'?'+urllib.parse.urlencode({'docket_entry__docket':did,'is_available':'true','page_size':60}))
    M['list_calls'].append(round(lat,2)); M['resolved']+=1
    docs=[x for x in (d.get('results') or []) if x.get('is_available') and x.get('filepath_local')]
    present=set()
    for x in docs:
        de=(x.get('description') or '').lower()
        if re.search(r'engineer|forensic|haag|structural (eval|analysis)|geotechnical',de): present.add('ENGINEER_REPORT')
        if re.search(r'denial|coverage (determination|decision)|reservation of rights',de): present.add('DENIAL')
        if re.search(r'estimate|xactimate|appraisal award',de): present.add('ESTIMATE')
    accepted = bool(present & {'ENGINEER_REPORT','DENIAL','ESTIMATE'})
    if accepted:
        M['accepted']+=1
        # time one representative download (free static storage)
        if docs:
            x=docs[0]; su='https://storage.courtlistener.com/'+x['filepath_local']; t=time.time()
            try:
                with urllib.request.urlopen(urllib.request.Request(su,headers={'User-Agent':UA}),timeout=120) as rr: b=rr.read()
                dt=time.time()-t; M['downloads'].append({'bytes':len(b),'sec':round(dt,2),'MBps':round(len(b)/1e6/max(dt,0.01),2)})
            except Exception as e: pass
    print('  docket %s %.2fs docs=%d hv=%s accept=%s'%(did,lat,len(docs),sorted(present),accepted),flush=True)
def avg(x): return round(sum(x)/len(x),2) if x else None
summary={'search_latency_avg_s':avg(M['search_calls']),'list_latency_avg_s':avg(M['list_calls']),
 'download_MBps_avg':avg([d['MBps'] for d in M['downloads']]),
 'candidates_all':M['candidates_all'],'candidates_confirmed_hv':M['candidates_confirmed_hv'],
 'dockets_resolved':M['resolved'],'accepted':M['accepted'],
 'engineer_biased_accept_rate_pct':round(100*M['accepted']/max(1,M['resolved']),1),
 'raw':M}
json.dump(summary,open(OUT,'w',encoding='utf-8'),indent=2)
print('BENCH DONE | search %.2fs | list %.2fs | dl %.1fMB/s | engineer-biased accept %.0f%% (%d/%d)'%(summary['search_latency_avg_s'] or 0,summary['list_latency_avg_s'] or 0,summary['download_MBps_avg'] or 0,summary['engineer_biased_accept_rate_pct'],M['accepted'],M['resolved']),flush=True)
