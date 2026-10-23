# Controlled Knowledge-Improvement Process (Design + hooks)

A governed loop so the KB grows without ever auto-promoting AI guesses into "verified knowledge." **Document ingestion and retrieval are never described as permanent model learning.**

## The loop
1. **Identify a knowledge gap** — a claim problem with no / low-quality retrieval (e.g., retrieval returns <N records or none with a genuine conclusion).
2. **Search existing intelligence** for the closest records (the retriever already does this).
3. **Propose research / evidence collection** — the missing document type (denial letter, independent estimate, engineer report) or the state-law question.
4. **Draft a CANDIDATE intelligence record** — same schema, `verification_status = CANDIDATE_UNREVIEWED`, with its source documents.
5. **Identify supporting source documents** (file + page) — no candidate without a citation.
6. **Route for review** — `expert_review_status = PENDING_EXPERT_REVIEW`; a qualified adjuster/attorney confirms or rejects.
7. **Promote only on approval** — approved → `verification_status = EXPERT_APPROVED`, added to the active retrieval index; rejected → archived with reason.
8. **Preserve versions + review history** — every record keeps `schema_version`; superseded versions are retained (append-only), never overwritten.
9. **Benchmark the addition** — re-run the competency + holdout scenarios; keep the change only if it does not regress them.

## Guardrails
- No AI-generated recommendation is promoted to verified knowledge automatically.
- A candidate with no source citation cannot be created.
- The six knowledge categories stay separated through the whole loop.
