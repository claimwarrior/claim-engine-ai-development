# Claim Engine — AI Development

Pro-policyholder property-insurance **claim intelligence** built from public property-insurance
litigation (CourtListener/RECAP). This repository holds the **pipeline code** and the **de-identified
knowledge-base deliverables** so development can continue in the cloud (Claude Code), be reviewed
independently (Codex), and be integrated into the production Claim Engine by the Claim Warriors developer.

**This repo contains code + text only.** No original court PDFs, datasets, ZIP archives, credentials, or
customer data. See `PROJECT_CONTEXT.md` for the full picture and `SOURCE_DATA_MANIFEST.md` for how to
rebuild the source corpus from the public record.

## Layout
```
pipeline/            Active acquisition / extraction / intelligence scripts (CourtListener REST + bulk data)
knowledge-base/      Versioned KB deliverables v1.0–v1.3 (schemas, intelligence JSON/JSONL, playbooks, docs)
docs/                Assessments: API scalability, bulk-discovery, scaling model, final answers
PROJECT_CONTEXT.md   Architecture, pipeline, versions, benchmarks, known issues, next priorities
SOURCE_DATA_MANIFEST.md   What the external corpus is and how to reproduce it (no private paths)
requirements.txt     Dependencies (Python stdlib + external binaries)
.gitignore           Excludes binaries, datasets, secrets, caches, transcripts
```

## Running the pipeline
Prerequisites: Python 3.11+, poppler (`pdftotext`, `pdfinfo`, `pdftoppm`), optional tesseract (OCR), a
CourtListener API token supplied at runtime (never committed).

```bash
# Bulk discovery (offline, 0 API calls) — stream the free dockets file and filter to insurance cases
python pipeline/bulk_discover.py <dockets_bz2_url> <max_compressed_MB> candidates.jsonl metrics.json

# Resolve + download a controlled batch (needs a CourtListener token; paced 15s/call)
python pipeline/bulk_resolve.py <token_file> ./work candidates.jsonl dedup.txt <N_accepts>

# Read documents into intelligence (needs poppler; tesseract for scanned docs)
python pipeline/v13_readfirst.py ./work <poppler_bin>
python pipeline/v13_issues_rels.py ./work
```

The scripts are standard-library only (urllib, bz2, csv, concurrent.futures, hashlib). The knowledge-base
retrieval prototype optionally uses numpy.

## Safety & provenance
- Every evidence proposition is source-cited (document + page) and provenance-labeled
  (`SOURCE_EXTRACTED` / `AI_DERIVED`); nothing is expert-verified.
- The intelligence files in this repo were PII-sanitized (emails, phones, addresses, ID numbers redacted).
- Original filings are third-party public records that may contain copyrighted exhibits and PII — they are
  **not** redistributed here; de-identify and clear with counsel before any external use.

## Unattended worker (review branch)

The scheduled worker is prepared in [deployment/README.md](deployment/README.md).
All schedules and acquisition remain disabled. The legacy `bulk_resolve.py` entrypoint now
refuses acquisition; its former token-file arguments are retired. New scheduled execution
requires the reviewed configuration, explicit enablement, and initialized/restored durable state.
Run offline regression tests with `python -m unittest discover -s tests -v`.
