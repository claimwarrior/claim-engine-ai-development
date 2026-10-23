# -*- coding: utf-8 -*-
"""v1.2.1 Phase 5 - source document manifest. Inventories every source PDF (sha256, bytes, page count,
case-relative path) and maps each document to the proposition ids extracted from it. The ~2.5 GB of PDFs
are NOT embedded in the delivery zip; this manifest + the hashes make the corpus resolvable and
reproducible (originals are public CourtListener/RECAP dockets). Honest: records exactly what is on disk,
flags cases with no source document."""
import os, sys, json, hashlib, subprocess, collections
PKG=sys.argv[1]; PBIN=sys.argv[2]; PROPS=sys.argv[3]; OUT=sys.argv[4]
props=[json.loads(l) for l in open(PROPS,encoding='utf-8')]
prop_by_doc=collections.defaultdict(list)
for p in props: prop_by_doc[(p['case_id'],p['source_document'])].append(p['proposition_id'])
def pagecount(p):
    try:
        o=subprocess.run([os.path.join(PBIN,'pdfinfo'),p],capture_output=True,timeout=60).stdout.decode('utf-8','ignore')
        for ln in o.splitlines():
            if ln.lower().startswith('pages:'): return int(ln.split(':')[1].strip())
    except Exception: pass
    return None
def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for ch in iter(lambda:f.read(1<<20),b''): h.update(ch)
    return h.hexdigest()
folders=[f for f in sorted(os.listdir(PKG)) if f.startswith('case') and os.path.isdir(os.path.join(PKG,f))]
docs=[]; mapping=[]; total_bytes=0; nodoc=[]; did=0
for folder in folders:
    cdir=os.path.join(PKG,folder); pdfs=[fn for fn in sorted(os.listdir(cdir)) if fn.lower().endswith('.pdf')]
    if not pdfs: nodoc.append(folder); continue
    for fn in pdfs:
        pth=os.path.join(cdir,fn); sz=os.path.getsize(pth); total_bytes+=sz; did+=1
        pids=prop_by_doc.get((folder,fn),[])
        rec={'document_id':'CE-DOC-%05d'%did,'case_id':folder,'filename':fn,
          'local_relative_path':'%s/%s'%(folder,fn),'bytes':sz,'sha256':sha256(pth),
          'page_count':pagecount(pth),'propositions_extracted':len(pids),
          'source_origin':'public court filing (CourtListener/RECAP docket)'}
        docs.append(rec)
        mapping.append({'document_id':rec['document_id'],'case_id':folder,'filename':fn,
          'proposition_ids':pids,'num_propositions':len(pids)})
with open(os.path.join(OUT,'SOURCE_DOCUMENT_MANIFEST.jsonl'),'w',encoding='utf-8') as f:
    for r in docs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(os.path.join(OUT,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'),'w',encoding='utf-8') as f:
    for r in mapping: f.write(json.dumps(r,ensure_ascii=False)+'\n')
gb=total_bytes/1024/1024/1024
md=['# Source Recovery Status (v1.2.1)','',
 f'- Source documents inventoried: **{len(docs)}** PDFs across **{len(folders)-len(nodoc)}** cases',
 f'- Total source size: **{gb:.2f} GB**',
 f'- Cases with NO source document on disk: **{len(nodoc)}** (listed below; marked SOURCE_UNAVAILABLE in the completion manifest)',
 f'- Documents linked to >=1 extracted proposition: **{sum(1 for d in docs if d["propositions_extracted"]>0)}**','',
 '## Storage / resolvability','',
 'The source PDFs (~2.5 GB) are intentionally NOT bundled inside the delivery zip to keep it portable.',
 'This manifest makes the corpus **resolvable and reproducible**:','',
 '1. Each document carries a `sha256` hash + `bytes` + `local_relative_path` for integrity verification',
 '   against the local source repository (the `package/` case-folder tree).',
 '2. Every document originates from a **public CourtListener/RECAP docket**; the originals can be',
 '   re-acquired from the public record without additional paid API charges where free copies exist.',
 '3. `SOURCE_TO_INTELLIGENCE_MAPPING.jsonl` ties each document to the proposition ids extracted from it,',
 '   so any intelligence record traces back to a specific file + page.','',
 '## Cases without a source document on disk','',
 *[f'- {c}' for c in nodoc]]
open(os.path.join(OUT,'SOURCE_RECOVERY_STATUS.md'),'w',encoding='utf-8').write('\n'.join(md))
print('SOURCE MANIFEST: docs',len(docs),'| size %.2f GB'%gb,'| cases w/o source',len(nodoc))
