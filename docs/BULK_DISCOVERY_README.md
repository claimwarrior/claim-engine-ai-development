# Claim Engine — Bulk Discovery v1.0

A working, measured pipeline that discovers property-insurance litigation cases from **free CourtListener bulk data** (no REST search calls), then resolves and downloads original documents with minimal API usage, and feeds the existing Claim Engine v1.3 read-first intelligence stage.

## Why
The prior pipeline used the REST **search** API for discovery — capped at 1,000 requests/day and ~50 calls per accepted case (~20 cases/day). Bulk data moves discovery **offline and unlimited**, leaving the REST API for per-docket **resolution** only.

## Architecture (independent, resumable stages)
```
Stage A  Discovery        bulk_discover.py     dockets bulk CSV -> offline insurance filter      0 API calls
Stage B  Qualification    hv_filter.py         rank candidates by 10 evidence signals            0 API calls
Stage C  Resolution       bulk_resolve.py      1 REST recap-documents call per candidate         1 API/docket
Stage D  Download         downloader.py        concurrent free-storage PDF download              0 API (free)
Stage E  Reading          v13_readfirst.py     pdftotext + OCR; content-based doc typing         0 API
Stage F  Intelligence     v13_issues_rels.py   issues, propositions, relationships (v1.3 schema) 0 API
```
Each stage has its own inputs/outputs and checkpoints; a failure in E/F never repeats A–D (PDFs and candidates are cached on disk, deduped by SHA-256 and docket id).

## Quick start
```bash
# Stage A — discover insurance cases from bulk data (bounded sample; raise the MB to process more)
python 02_Bulk_Data_Ingestion/bulk_discover.py \
  https://com-courtlistener-storage.s3.amazonaws.com/bulk-data/dockets-2026-09-30.csv.bz2 \
  80 candidates.jsonl discovery_metrics.json

# Stage C/D — resolve + download a controlled batch (needs a CourtListener token; paced 15s/call)
python 05_Document_Downloader/bulk_resolve.py token.txt ./work candidates.jsonl dedup.txt 12

# Stage E/F — read + extract into the v1.3 intelligence schema
python 06_Document_Processing/v13_readfirst.py ./work <poppler_bin>
python 07_Intelligence_Extraction_Integration/v13_issues_rels.py ./work
```

## Dependencies
Python standard library only for the bulk/download/resolve code (urllib, bz2, csv, concurrent.futures, hashlib). External binaries: **poppler** (pdftotext/pdftoppm/pdfinfo) and optional **tesseract** (OCR). Optional **numpy** for the v1.2.1 TF-IDF retrieval. No API keys are packaged — supply a CourtListener token at runtime for Stage C only.

## Compatibility
Output records use the exact v1.3 developer-package schema (CE-CASE-*, CE-PROP3-*, CE-ISSUE3-*, document manifests, source references). Bulk-discovered cases index into the existing retrieval component with no changes, and feed AI Chat / AI Inspection / AI vs. Carrier as the v1.3 cases do. The existing 359 + 20 cases and the CRM architecture are untouched.

## Honesty
- Bulk discovery finds **candidates**; evidence classification and tiering come from **reading the actual documents** (Stage E), never from docket titles.
- `likely_loss_type` at discovery is a coarse hint (carrier names contain "Fire"/"Casualty"); real loss type needs the documents.
- Every proposition keeps a page-level source citation and SOURCE_EXTRACTED / AI_DERIVED provenance; nothing is marked expert-verified.
