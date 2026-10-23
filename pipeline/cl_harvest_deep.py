import json, sys, urllib.request, urllib.parse, time, csv, collections
TOK=open(sys.argv[1],encoding='utf-8').read().strip(); OUT=sys.argv[2]
PAGES=int(sys.argv[3]) if len(sys.argv)>3 else 3   # how many pages deep per query
def call_url(url):
    req=urllib.request.Request(url,headers={'Authorization':'Token '+TOK,'User-Agent':'ClaimEngine-research/0.5'})
    for a in range(6):
        try:
            with urllib.request.urlopen(req,timeout=70) as r: return r.getcode(), json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==429:
                w=int(e.headers.get('Retry-After','15') or 15); print('  429 wait',min(w,30),flush=True); time.sleep(min(w,30)); continue
            raise
        except Exception:
            if a==5: raise
            time.sleep(4)
    raise RuntimeError('retries')
BASE='https://www.courtlistener.com/api/rest/v4/search/'
# same balanced categories, but we go DEEP (pages 2..PAGES) to reach fresh dockets
Q=[('roof_wind_hail','hail damage roof insurance engineer report'),('roof_wind_hail','wind uplift roof shingles insurance'),
 ('roof_wind_hail','cosmetic hail damage roof insurance expert'),('roof_wind_hail','TPO EPDM flat roof hail insurance claim'),
 ('fire_smoke','fire damage total loss insurance claim expert'),('fire_smoke','smoke soot contamination insurance expert report'),
 ('fire_smoke','electrical fire cause origin insurance'),('fire_smoke','fire damage demolition repair code upgrade insurance'),
 ('water_plumbing','pipe burst water damage insurance engineer'),('water_plumbing','plumbing failure supply line water damage insurance'),
 ('water_plumbing','sewer backup water damage insurance engineer'),('water_plumbing','slab leak water damage insurance claim'),
 ('structural_foundation','foundation movement settlement insurance engineer'),('structural_foundation','building collapse insurance engineer report'),
 ('structural_foundation','framing structural failure insurance engineer'),
 ('commercial_bi','commercial property damage insurance engineer report'),('commercial_bi','business interruption insurance claim loss'),
 ('other_losses','lightning damage insurance engineer report'),('other_losses','fallen tree roof damage insurance claim'),
 ('other_losses','vehicle into building insurance damage'),('other_losses','freeze damage burst pipe insurance claim'),]
RPT=('report','evaluation','estimate','inspection','assessment','exhibit','forensic','xactimate','engineer','deposition','affidavit','declaration')
NEG=('dylann','criminal','psychiatr','sentenc','indictment','habeas','immigration','patent','trademark','controlled substance','plea agreement')
pool={}; calls=0
def save():
    cols=['storage_url','category','caseName','court','docketNumber','docket_id','document_number','page_count','date_filed','description','query','page']
    with open(OUT,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
        for r in pool.values(): w.writerow(r)
for cat,q in Q:
    url=BASE+'?'+urllib.parse.urlencode({'q':q,'type':'rd','page_size':40,'order_by':'score desc'})
    pagenum=0
    while url and pagenum<PAGES:
        try: code,d=call_url(url); calls+=1
        except Exception as e: print('stop',q,e,flush=True); url=None; break
        pagenum+=1
        add=0
        for r in (d.get('results') or []):
            dl=r.get('filepath_local'); desc=(r.get('description') or '').strip(); low=desc.lower()
            case=(r.get('caseName') or ''); ctx=low+' '+case.lower()
            if not (r.get('is_available') and dl): continue
            if any(n in ctx for n in NEG): continue
            if not any(k in low for k in RPT): continue
            su='https://storage.courtlistener.com/'+dl
            if su in pool: continue
            pool[su]={'storage_url':su,'category':cat,'caseName':case,'court':(r.get('court') or ''),'docketNumber':r.get('docketNumber') or '',
              'docket_id':r.get('docket_id') or '','document_number':r.get('document_number') or '','page_count':r.get('page_count') or '',
              'date_filed':r.get('dateFiled') or '','description':desc[:150],'query':q,'page':pagenum}; add+=1
        print(f'[{cat}] "{q[:30]}" p{pagenum}: +{add} pool={len(pool)} (calls={calls})',flush=True)
        url=d.get('next'); save(); time.sleep(12)
save()
print('DEEP POOL',OUT,'rows',len(pool),'dockets',len(set(r["docket_id"] for r in pool.values())),'| total API calls:',calls,flush=True)
