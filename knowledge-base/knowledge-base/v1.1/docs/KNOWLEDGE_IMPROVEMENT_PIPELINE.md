# Knowledge Improvement Pipeline (v1.1)

Controlled growth with human-gated promotion. Code: `knowledge_ingestion.py`, `knowledge_promotion.py`, `knowledge_versioning.py`. Append-only version store (`data/knowledge_versions.jsonl`); approved records in `data/approved_knowledge.jsonl`.

## States
SOURCE_EXTRACTED | AI_DERIVED | PENDING_REVIEW | EXPERT_APPROVED | REJECTED | SUPERSEDED

## Loop
1. `detect_gap(query)` — low/zero retrieval or no documented carrier position => gap + suggested research.
2. `ingest_candidate(candidate, source_documents)` — requires >=1 source citation; writes AI_DERIVED then PENDING_REVIEW.
3. Human review: `promote(record_id, approver)` — REQUIRES a named approver => EXPERT_APPROVED + added to active index; or `reject(...)`, or `supersede(...)`.
4. Every version is appended, never overwritten; full history via `history(record_id)`.

## Guardrails (verified in the demo)
- No candidate without a source citation.
- No automatic promotion; promotion needs a named human approver.
- Re-run the demos/competency as a benchmark after adding knowledge (do not keep a regression).
