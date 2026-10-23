# Source Data Manifest

This repository intentionally excludes all large/binary source data. Everything below is **reproducible
from public sources**; nothing here references a private local path or confidential source.

## What is NOT in this repo (and why)
| Data | Why excluded | How to obtain |
|---|---|---|
| Original court PDFs (RECAP filings) | Third-party public records; may contain copyrighted exhibits + PII; large | Fetch from CourtListener free static storage at runtime (see below) |
| Evidence-library / package ZIP archives (multi-GB) | Size; contain the PDFs above | Rebuilt by the pipeline scripts |
| Bulk `dockets` / `opinions` CSV dumps | Size (5–55 GB) | Stream from the public CourtListener S3 bucket |
| Technical-standard PDFs (NIST, FEMA) & large datasets (FEMA/CALFIRE/NFIRS CSV) | Size; third-party | Download from the issuing agencies as needed |

## Public sources (reproducible)
- **CourtListener REST API** — `https://www.courtlistener.com/api/rest/v4/` (search, recap-documents,
  dockets). Requires a free API token supplied at runtime. Rate limits: 20/min, 250/hr, 1,000/day rolling.
- **CourtListener bulk data** — `s3://com-courtlistener-storage/bulk-data/` (public, anonymous, listable
  over HTTPS). CSV (bzip2), Creative Commons Public Domain Mark 1.0, quarterly full snapshots. Key file:
  `dockets-<YYYY-MM-DD>.csv.bz2` (~5 GB) — case-level metadata incl. `nature_of_suit`, `case_name`,
  `pacer_case_id`.
- **RECAP document storage** — `https://storage.courtlistener.com/<filepath_local>` (free, not
  rate-limited). `filepath_local` is obtained per docket from the `recap-documents` endpoint.

## Traceability
Each knowledge record links back to its source document via a stable `document_id` and page number
(`knowledge-base/.../SOURCE_DOCUMENT_MANIFEST.jsonl`, `EVIDENCE_SOURCE_REFERENCES.jsonl`,
`SOURCE_TO_INTELLIGENCE_MAPPING.jsonl`). Document IDs include SHA-256 hashes so a re-fetched corpus can be
integrity-checked against the intelligence. The `document_id` → original-filing resolution uses the
public CourtListener identifiers above; no private storage location is required.

## Reproducing the corpus
1. Stream the bulk `dockets` file and filter to insurance cases (`pipeline/bulk_discover.py`) — 0 API calls.
2. Resolve + download per-docket documents (`pipeline/bulk_resolve.py`) using a runtime token.
3. Read + extract (`pipeline/v13_readfirst.py`, `pipeline/v13_issues_rels.py`).

The ~10k–40k ceiling of genuinely evidence-rich insurance cases (and the 1,000/day resolve cap) are
documented in `docs/` and `PROJECT_CONTEXT.md`.
