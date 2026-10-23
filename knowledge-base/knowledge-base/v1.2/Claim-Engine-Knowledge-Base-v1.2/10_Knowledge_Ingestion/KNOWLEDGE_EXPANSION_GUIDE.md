# Knowledge Expansion & Maintenance Guide

Repeatable ingestion (code in `knowledge_ingestion_pipeline/`):
1 acquire source doc → 2 classify document → 3 identify case & issues → 4 extract evidence propositions (source-supported only) → 5 attribute to source (file+page) → 6 extract technical intelligence → 7 create strategy relationships → 8 duplicate detection (by docket id / content hash) → 9 set verification/review status → 10 version (append-only) → 11 rebuild retrieval index.

**Provenance states:** SOURCE_EXTRACTED | AI_DERIVED | PENDING_REVIEW | EXPERT_APPROVED | REJECTED | SUPERSEDED.

`knowledge_ingestion.ingest_candidate()` requires a source citation and sets PENDING_REVIEW; `knowledge_promotion.promote()` requires a **named** approver to reach EXPERT_APPROVED. AI-derived interpretations are never auto-approved. Lineage and historical references are preserved; see `knowledge_version_manifest.json`.
