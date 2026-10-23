# -*- coding: utf-8 -*-
"""Phase 10 - assemble Claim-Engine-Bulk-Discovery-v1.0 (11 folders) from the verified components,
benchmark results, and docs. Reuses the v1.3 read/extract/intelligence code (compatibility preserved).
No secrets packaged. Zips with forward-slash entries."""
import os, sys, json, shutil, zipfile
SCR=sys.argv[1]; V13=sys.argv[2]; OUT=sys.argv[3]
def W(p,s): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
def cp(src,dstdir,name=None):
    if os.path.exists(src):
        os.makedirs(dstdir,exist_ok=True); shutil.copyfile(src,os.path.join(dstdir,name or os.path.basename(src)))
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
F=lambda n: os.path.join(OUT,n)
# 01
cp(os.path.join(SCR,'BULK_DATA_ACCESS_VERIFICATION.md'),F('01_Bulk_Data_Access_Verification'))
# 02 ingestion
cp(os.path.join(SCR,'bulk_discover.py'),F('02_Bulk_Data_Ingestion'))
W(F('02_Bulk_Data_Ingestion/README.md'),'# 02 Bulk Data Ingestion\n\n`bulk_discover.py` streams the free CourtListener `dockets` bulk CSV (S3, CC Public Domain) and filters to property-insurance litigation OFFLINE (0 API calls).\n\nUsage:\n```\npython bulk_discover.py <dockets_bz2_url> <max_compressed_MB> <out_candidates.jsonl> <out_metrics.json>\n```\nBounded by max_compressed_MB for controlled runs; omit the bound (set large) to process the full 5.1GB file (~90 min local).\n')
# 03 discovery outputs
cp(os.path.join(V13,'bulk','discovery_metrics.json'),F('03_Case_Discovery'))
# ship a sample of candidates (first 2000) to keep the package light
cand=os.path.join(V13,'bulk','insurance_candidates.jsonl')
if os.path.exists(cand):
    os.makedirs(F('03_Case_Discovery'),exist_ok=True)
    lines=open(cand,encoding='utf-8').read().splitlines()
    open(F('03_Case_Discovery/insurance_candidates_sample.jsonl'),'w',encoding='utf-8').write('\n'.join(lines[:2000]))
    W(F('03_Case_Discovery/README.md'),'# 03 Case Discovery\n\n`insurance_candidates_sample.jsonl` = first 2,000 of %d insurance candidates found in an 80 MB slice of the dockets file (full file extrapolates to ~1.39M). `discovery_metrics.json` has the measured throughput. Ranking: RECAP-resolvable (has pacer_case_id) + property-name first. `likely_loss_type` is a COARSE hint only - real loss type comes from reading documents.\n'%len(lines))
# 04 high-value filter
cp(os.path.join(SCR,'hv_filter.py'),F('04_High_Value_Filter'))
W(F('04_High_Value_Filter/README.md'),'# 04 High-Value Filter\n\n`hv_filter.py` - configurable 10-signal candidate scorer + A/B/C/REJECT tiering. **Titles/descriptions are used for RANKING ONLY; final evidence classification comes from reading documents** (folder 06). Override `DEFAULT_SIGNALS` / `TIER_RULES` to retune without code changes. Measured engineer-biased accept rate ~25% vs 2.7% description-naive.\n')
# 05 downloader
cp(os.path.join(SCR,'downloader.py'),F('05_Document_Downloader'))
cp(os.path.join(SCR,'bulk_resolve.py'),F('05_Document_Downloader'))
W(F('05_Document_Downloader/README.md'),'# 05 High-Speed Document Downloader\n\n`downloader.py` - concurrent downloads (configurable workers), retry+exponential backoff, SHA-256 dedup, per-file checkpoint manifest (resumable), integrity size check, failure logging. Downloads come from free static storage (NOT rate-limited); concurrency is the throughput lever.\n\n`bulk_resolve.py` - Stage B/C bridge: bulk candidates -> 1 REST `recap-documents` call each -> high-value filter -> concurrent download. Paced >=15s/call for the 1000/day cap.\n\nMeasured: single-stream ~1 MB/s, 6x parallel chunks ~7.5 MB/s in-sandbox (environment-bound; a same-region cloud VM sees 50-100+ MB/s).\n')
# 06 processing (reuse v1.3 read-first)
for f in ['v13_readfirst.py','classify13.py','classify12.py','v13_ocr.py']:
    cp(os.path.join(SCR,f),F('06_Document_Processing'))
W(F('06_Document_Processing/README.md'),'# 06 Document Processing\n\nRead-first text extraction (pdftotext + OCR sidecar), content-based document typing, and the 12-type statement classifier (classify13). Produces DOCUMENT_PROCESSING_STATUS and page-level source refs. OCR via tesseract when a PDF has no text layer.\n')
# 07 intelligence integration (reuse)
for f in ['v13_issues_rels.py','v13_retier.py','v13_reusable_graph.py']:
    cp(os.path.join(SCR,f),F('07_Intelligence_Extraction_Integration'))
W(F('07_Intelligence_Extraction_Integration/README.md'),'# 07 Intelligence Extraction Integration\n\nReuses the existing Claim Engine v1.3 read-first intelligence stage: issues, evidence propositions (12 types incl. CARRIER_ENGINEER vs INDEPENDENT_ENGINEER vs COURT_REPORTED_CARRIER_POSITION), content-based re-tiering, provisional relationships, and reusable lessons. Output schema is identical to the v1.3 developer package - drop-in compatible.\n')
# 08 retrieval integration (pointer)
W(F('08_Retrieval_Integration/README.md'),'# 08 Retrieval Integration\n\nUnchanged from Claim Engine v1.2.1/v1.3 (07_Knowledge_Retrieval): pure-Python TF-IDF + structured metadata filter + evidence-quality ranking, with source citations. Bulk-discovered cases carry the same record schema, so they index with no retrieval-code changes. See the v1.3 package folder 12_Knowledge_Retrieval.\n')
# 09 benchmark results
os.makedirs(F('09_Benchmark_Results'),exist_ok=True)
for f in [('bulk','discovery_metrics.json'),('bulk_bench','bulk','resolve_metrics.json')]:
    p=os.path.join(V13,*f); cp(p,F('09_Benchmark_Results'))
cp(os.path.join(V13,'_bench_results.json'),F('09_Benchmark_Results'),'rest_api_benchmark.json')
cp(os.path.join(SCR,'BENCHMARK_COMPARISON.md'),F('09_Benchmark_Results'))
# 10 cost & scaling
cp(os.path.join(SCR,'SCALING_MODEL.md'),F('10_Cost_And_Scaling_Model'))
# 11 developer docs
cp(os.path.join(SCR,'BULK_DISCOVERY_README.md'),F('11_Developer_Documentation'),'README.md')
cp(os.path.join(SCR,'FINAL_ANSWERS.md'),F('11_Developer_Documentation'))
W(F('11_Developer_Documentation/requirements.txt'),'# Python: standard library only (urllib, bz2, csv, concurrent.futures, hashlib, json).\n# Optional: numpy (for the v1.2.1 TF-IDF retrieval component).\n# External binaries: poppler (pdftotext, pdftoppm, pdfinfo); tesseract (OCR, optional).\n# No API keys or secrets are packaged. Provide a CourtListener token at runtime for the resolve stage.\n')
# zip
zp=os.path.join(os.path.dirname(OUT),'Claim-Engine-Bulk-Discovery-v1.0.zip')
if os.path.exists(zp): os.remove(zp)
n=0
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for dp,_,fs in os.walk(OUT):
        for fn in fs:
            full=os.path.join(dp,fn); arc='Claim-Engine-Bulk-Discovery-v1.0/'+os.path.relpath(full,OUT).replace(os.sep,'/'); z.write(full,arc); n+=1
print('PACKAGED',n,'files into 11 folders ->',zp)
print('folders:',sorted(os.listdir(OUT)))
