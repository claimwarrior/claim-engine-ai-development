# -*- coding: utf-8 -*-
"""v1.3 OCR pass for scanned source documents (no text layer). Rasterizes each needs_ocr PDF with
poppler pdftoppm (200 dpi) and runs tesseract per page, writing a <pdf>.ocr.txt sidecar (form-feed
separated pages) that v13_extract reads as a fallback. Requires tesseract on PATH or at TESS_EXE.
Honest: if tesseract is unavailable it exits with a clear message and changes nothing - no fake text."""
import os, sys, json, subprocess, tempfile, shutil, glob
BASE=sys.argv[1]; PBIN=sys.argv[2]
TESS=os.environ.get('TESS_EXE') or shutil.which('tesseract')
status=os.path.join(BASE,'intel','_doc_text_status.jsonl')
if not TESS:
    print('NO_TESSERACT: install tesseract (winget UB-Mannheim.TesseractOCR) or set TESS_EXE. Script ready; nothing changed.'); sys.exit(2)
docs=[json.loads(l) for l in open(status,encoding='utf-8')] if os.path.exists(status) else []
need=[d for d in docs if d.get('ocr_status')=='needs_ocr']
print('tesseract:',TESS,'| docs needing OCR:',len(need),flush=True)
SRC=os.path.join(BASE,'source_documents'); done=0; chars=0
pdftoppm=os.path.join(PBIN,'pdftoppm')
for d in need:
    pdf=os.path.join(SRC,d['local_relative_path'].replace('/',os.sep))
    if not os.path.exists(pdf): continue
    side=pdf+'.ocr.txt'
    if os.path.exists(side): done+=1; continue
    tmp=tempfile.mkdtemp()
    try:
        subprocess.run([pdftoppm,'-png','-r','200','-l','30',pdf,os.path.join(tmp,'pg')],capture_output=True,timeout=300)
        pages=[]
        for png in sorted(glob.glob(os.path.join(tmp,'pg*.png'))):
            try:
                out=subprocess.run([TESS,png,'stdout','--psm','6'],capture_output=True,timeout=120).stdout.decode('utf-8','ignore')
            except Exception: out=''
            pages.append(out)
        txt='\x0c'.join(pages)
        if len(txt.strip())>100:
            open(side,'w',encoding='utf-8').write(txt); done+=1; chars+=len(txt)
    finally:
        shutil.rmtree(tmp,ignore_errors=True)
    if done%10==0: print('  ocr done',done,'/',len(need),flush=True)
print('OCR DONE | sidecars written/exist:',done,'/',len(need),'| chars:',chars,flush=True)
