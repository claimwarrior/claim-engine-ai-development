# Developer Implementation Checklist

1. **Import knowledge** — load 01-05 `.jsonl` + schemas. *Acceptance:* counts match KNOWLEDGE_COVERAGE_SUMMARY (359/308/92/31).
2. **Build retrieval index** — run `07_Knowledge_Retrieval/.../hybrid_retrieval.py`. *Acceptance:* a query returns ranked issues with citations + `why_matched`.
3. **Wire the 9 reasoning modules** (06) to your LLM, provider-neutral. *Acceptance:* each module returns valid JSON per its output schema.
4. **Implement the RAG loop** — retrieved records as context; never fine-tune on them. *Acceptance:* every historical statement in output carries a citation.
5. **Enforce source separation** — keep `[ACTIVE] / [HISTORICAL KB] / [GENERAL] / [AI]` distinct. *Acceptance:* output schema labels present on every item.
6. **Evidence gate** — CHALLENGE only with a documented carrier position + contradicting evidence. *Acceptance:* scenarios 2 & 4 return CARRIER POSITION POTENTIALLY SUPPORTED; scenario with no carrier position returns INSUFFICIENT EVIDENCE.
7. **Tenant isolation + auth** — wrap retrieval/analysis; never cross-use active-claim data. *Acceptance:* historical KB only is shared; active data stays tenant-scoped.
8. **Human-review gate** — AI_DERIVED never auto-promotes to EXPERT_APPROVED. *Acceptance:* promotion requires a named approver.
9. **Run acceptance tests** (09). *Acceptance:* all five behaviors reproduced.
10. **Production eval** — stand up an eval set before go-live. *Acceptance:* measured, not assumed.
