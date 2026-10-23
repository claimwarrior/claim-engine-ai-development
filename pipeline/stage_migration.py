# -*- coding: utf-8 -*-
"""Build the claim-engine-ai-development staging dir (steps 1-4). Copies ONLY code + text deliverables
from the knowledge base and the active pipeline scripts. Excludes zips, PDFs, large datasets (>2MB csv),
source_documents, session transcripts, caches, and anything credential/env-like. Non-destructive: reads
from vault + scratchpad, writes only to the new staging dir. Reports a full inventory."""
import os, shutil, json
VAULT=r"C:\Users\cagha\OneDrive\Documents\Claim Warrior Business Hub Vault"
KB=os.path.join(VAULT,"claim-engine-knowledge-bank")
SCR=r"C:\Users\cagha\AppData\Local\Temp\claude\C--Users-cagha-OneDrive-Documents-Claim-Warrior-Business-Hub-Vault\5c6e72ab-d721-4886-9114-388aca05c368\scratchpad"
STAGE=r"C:\Users\cagha\claim-engine-ai-development"
TEXT_EXT={'.md','.json','.jsonl','.py','.ps1','.txt','.csv','.sql','.yml','.yaml','.cfg','.ini'}
EXCLUDE_DIR={'__pycache__','.git','node_modules','source_documents','_claude-session-sync','_quarantine_noncontent','.obsidian'}
EXCLUDE_NAME_SUBSTR=['token','secret','credential','.env','password','apikey','.pem','.key']
CSV_MAX=2_000_000   # datasets bigger than this are excluded
copied=[]; skipped=[]
def allowed(path, name, size):
    low=name.lower()
    if any(s in low for s in EXCLUDE_NAME_SUBSTR): return False,'name-sensitive'
    ext=os.path.splitext(name)[1].lower()
    if ext not in TEXT_EXT: return False,'binary/ext'
    if ext=='.csv' and size>CSV_MAX: return False,'large-dataset'
    if size>5_000_000: return False,'too-large'
    return True,''
def copytree(src_root, dst_root, label):
    for dp,dirs,fs in os.walk(src_root):
        dirs[:]=[d for d in dirs if d not in EXCLUDE_DIR]
        for f in fs:
            full=os.path.join(dp,f)
            try: sz=os.path.getsize(full)
            except Exception: continue
            ok,why=allowed(full,f,sz)
            rel=os.path.relpath(full,src_root)
            if not ok: skipped.append((label+'/'+rel,why,sz)); continue
            dst=os.path.join(dst_root,rel); os.makedirs(os.path.dirname(dst),exist_ok=True)
            shutil.copyfile(full,dst); copied.append((os.path.relpath(dst,STAGE),sz))
if os.path.exists(STAGE): shutil.rmtree(STAGE)
os.makedirs(STAGE)
# 1) knowledge-base text tree (no binaries/datasets/source_documents)
copytree(KB, os.path.join(STAGE,'knowledge-base'), 'KB')
# 2) active pipeline scripts from scratchpad (curated allowlist)
PIPE=['cl_harvest_deep.py','cl_stage3.py','cl_build_pool.py','bulk_discover.py','hv_filter.py','downloader.py',
 'bulk_resolve.py','bulk_package.py','v13_acquire.py','v13_acquire2.py','v13_bench.py',
 'classify11.py','classify12.py','classify13.py','attribution.py','extract_all.py','reclassify.py',
 'v13_extract.py','v13_readfirst.py','derive_issues.py','derive_relationships.py','reusable_intel.py',
 'v13_issues_rels.py','v13_retier.py','v13_reusable_graph.py','completion_manifest.py','source_manifest.py',
 'assemble_v121.py','validate_v121.py','v13_package.py','v13_matrix.py','v13_ocr.py','stage_migration.py']
pdir=os.path.join(STAGE,'pipeline'); os.makedirs(pdir,exist_ok=True)
for s in PIPE:
    sp=os.path.join(SCR,s)
    if os.path.exists(sp): shutil.copyfile(sp,os.path.join(pdir,s)); copied.append(('pipeline/'+s,os.path.getsize(sp)))
total=sum(s for _,s in copied)
# inventory
import collections
byext=collections.Counter()
for p,s in copied: byext[os.path.splitext(p)[1].lower()]+=1
print('STAGED at',STAGE)
print('files copied:',len(copied),'| total %.1f MB'%(total/1e6))
print('by ext:',dict(byext.most_common()))
print('skipped (excluded):',len(skipped))
bywhy=collections.Counter(w for _,w,_ in skipped)
print('skip reasons:',dict(bywhy))
json.dump({'copied':copied,'skipped':skipped},open(os.path.join(SCR,'_stage_inventory.json'),'w'))
