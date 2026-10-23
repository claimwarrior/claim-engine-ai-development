# Claim Engine v1.3 - daily auto-resume. Runs the engineer-biased acquirer (self-limits on the
# CourtListener daily quota), then OCR -> extract -> issues/relationships -> reusable/graph -> package,
# building locally and copying the refreshed zips into the vault (avoids OneDrive file locks).
# SCRIPTS live in a stable vault _pipeline folder; working DATA (state + PDFs) stays in scratchpad.
# Resumable (skips already-resolved dockets). Free RECAP only ($0). Remove with: schtasks /delete /tn ClaimEngineV13Resume /f
$ErrorActionPreference = "Continue"
$PY   = "C:\Users\cagha\AppData\Local\Python\pythoncore-3.14-64\python.exe"
$PIPE = "C:\Users\cagha\OneDrive\Documents\Claim Warrior Business Hub Vault\claim-engine-knowledge-bank\knowledge-base\v1.3\_pipeline"
$V13  = "C:\Users\cagha\AppData\Local\Temp\claude\C--Users-cagha-OneDrive-Documents-Claim-Warrior-Business-Hub-Vault\5c6e72ab-d721-4886-9114-388aca05c368\scratchpad\v13"
$PBIN = "C:\Users\cagha\AppData\Local\Microsoft\WinGet\Packages\oschwartz10612.Poppler_Microsoft.Winget.Source_8wekyb3d8bbwe\poppler-25.07.0\Library\bin"
$TOK  = "C:\Users\cagha\courtlistener_token.txt"
$V121 = "C:\Users\cagha\OneDrive\Documents\Claim Warrior Business Hub Vault\claim-engine-knowledge-bank\knowledge-base\v1.2.1\Claim-Engine-Knowledge-Base-v1.2.1"
$VOUT = "C:\Users\cagha\OneDrive\Documents\Claim Warrior Business Hub Vault\claim-engine-knowledge-bank\knowledge-base\v1.3"
$LOUT = "$V13\_pkg\Claim-Engine-Knowledge-Base-v1.3-Expansion"
$env:TESS_EXE = "C:\Program Files\Tesseract-OCR\tesseract.exe"
if(-not (Test-Path $V13)){ "ABORT: working data dir missing ($V13). Re-seed from a Claude session before scheduling." ; exit 1 }
$logdir = "$VOUT\_pipeline\logs"; New-Item -ItemType Directory -Force $logdir | Out-Null
$log = "$logdir\resume_$(Get-Date -Format yyyyMMdd_HHmmss).log"
function Step($name,$a){ "=== $name @ $(Get-Date -Format HH:mm:ss) ===" | Tee-Object -FilePath $log -Append; & $PY $a 2>&1 | Tee-Object -FilePath $log -Append }
Step "ACQUIRE(engineer-biased)" @("$PIPE\v13_acquire2.py", $TOK, $V13, "$V13\_existing_dockets.txt", "1000", "5")
Step "OCR"         @("$PIPE\v13_ocr.py", $V13, $PBIN)
Step "EXTRACT"     @("$PIPE\v13_extract.py", $V13, $PBIN)
Step "ISSUES/REL"  @("$PIPE\v13_issues_rels.py", $V13)
Step "REUSE/GRAPH" @("$PIPE\v13_reusable_graph.py", $V13)
Step "PACKAGE"     @("$PIPE\v13_package.py", $V13, $V121, $LOUT)
Copy-Item "$V13\_pkg\Claim-Engine-Knowledge-Base-v1.3-Expansion.zip" "$VOUT\" -Force -ErrorAction SilentlyContinue
Copy-Item "$V13\_pkg\Claim-Engine-v1.3-Source-Documents.zip" "$VOUT\" -Force -ErrorAction SilentlyContinue
$dst="$VOUT\Claim-Engine-Knowledge-Base-v1.3-Expansion"
if(Test-Path $dst){ try{ Remove-Item $dst -Recurse -Force -ErrorAction Stop }catch{} }
robocopy "$LOUT" $dst /E /NFL /NDL /NJH /NJS /R:1 /W:1 | Out-Null
"DONE @ $(Get-Date -Format HH:mm:ss)" | Tee-Object -FilePath $log -Append
