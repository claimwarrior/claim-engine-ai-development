# Phase 0 — Measured Results (non-destructive)

**All work here is additive and backward-compatible. No existing data was modified. No paid API calls, no paid LLM evaluation, no bulk reprocessing, no irreversible migration were performed.** Deliverables are new files under `phase0/`. Do not begin Phase 1 until these results are reviewed.

## Summary of measured findings

| Item | Result | Verdict |
|---|---|---|
| **0-1 Label correctness** | v1.3 props validate directly; v1.2.1 validate via 2 documented aliases; validator exits 1 on any non-canonical label | ✅ Fixed, backward-compatible, no migration |
| **0-3 Canonical lineage** | v1.3 (classify13, 14 labels) canonical; v1.2.1 frozen-legacy + alias crosswalk | ✅ Documented |
| **0-2 Extraction consistency** | classify13 reproduces the shipped label on 98.9% of passages (368/372); **0 honesty-critical confusions** (no allegation→finding, no policy→carrier) | ✅ Deterministic; classifier matches shipped data |
| **0-2 Extraction accuracy** | **NOT yet measured** — requires SME gold labels. Worksheet of **67 passages (19 adversarial)** exported for review | ⏳ Awaiting SME + (gated) LLM pilot |
| **0-5 Graph data** | 20 cases: 3 edge types **populatable** (disputes-carrier-position, cites-policy, finding-resolves-issue); carrier-party & competing-expert edges **NOT populatable yet** | ✅ Assessed; graph activation scoped to the 3 viable edges |
| **Req-5 Retrieval quality** | hybrid precision@5 **0.70** (vs pure-TFIDF 0.53); recall@10 **0.38**; source-correctness **1.0**; embeddings OFF | ✅ Baseline set; embeddings = recall question only |
| **0-4 API throughput** | Consolidated from this session's Tier-3 measurements (below); fresh bounded confirmation offered at $0 incremental | ✅ Consolidated; paid tiers gated |

### Detail
- **Label audit / validator** — `phase0/canonical_schema/validate_labels.py`, `STATEMENT_TYPE_VOCABULARY.md`. The validator caught a real legacy mismatch (`ENGINEER_OPINION` not in the v1.3 vocabulary) → resolved by alias, not migration.
- **Graph-data assessment** — `phase0/graph_assessment/graph_data_coverage.json`. **Only 3 of the 7 candidate edge types are populatable from current data.** Carrier-party edges are blocked by empty case names (needs bounded enrichment, ~1 API call/case); competing-expert edges are blocked by 0% adversarial coverage (needs Phase-1 value-based acquisition). **This is the data verification that gates graph activation — do not build the blocked edge types yet.**
- **Retrieval benchmark** — `phase0/retrieval_benchmark/retrieval_baseline.json`. The structured-filter hybrid materially beats pure TF-IDF (0.70 vs 0.53), and provenance is perfect (1.0). **Recall (0.38) is the weak spot.** Recommendation: evaluate embeddings **only against recall**, on an SME-validated question set — do not enable speculatively.
- **Extraction consistency** — `phase0/evaluation/extraction_consistency.json`, harness `eval_harness.py`, worksheet `GOLDSET_WORKSHEET.jsonl`.

## Honest limitations of Phase 0 as run
- **Consistency ≠ accuracy.** 98.9% reproduction means the classifier is deterministic and matches the shipped data — it does **not** prove the labels are correct. Accuracy requires the SME-validated gold set.
- All retrieval/graph ground truth is **BOOTSTRAP (metadata-derived), flagged for SME review** — not independently verified.
- Numbers reflect the current 20-case v1.3 set (small); re-measure after any acquisition.

## SME validation process (required before accuracy claims — your adjustment #1)
1. A qualified reviewer (public adjuster + attorney for legal findings; engineer for competing technical evidence) fills `gold_label` + `sme_credential` in `GOLDSET_WORKSHEET.jsonl`.
2. Priority: the **19 adversarial** rows (court findings, carrier-reported-via-court, engineer splits, allegations near carrier positions) — the honesty-critical cases.
3. Run `eval_harness.score()` on the completed worksheet → precision/recall/F1 per type + honesty-critical confusion rates. **This becomes the accuracy baseline and the regression gate for every extraction change.**
4. Disagreements (SME vs pipeline) feed the semantic-debug loop (Phase 1-4).

## GATED — explicit scope & cost for your separate approval (not run)
**A. LLM-assisted + hybrid extraction comparison (your adjustment #2).** To decide regex-vs-alternative with data:
- Scope: run an LLM extraction pass over the **same 67-passage gold set** (and, if approved, ~50 original documents), score with `eval_harness` against SME gold labels, compare regex vs LLM vs hybrid on precision/recall/F1 + cost/latency.
- **Document-permission check first:** confirm the selected provider is contractually permitted to process these filings (public court records, but de-identified passages recommended).
- Estimated cost: **passage-only run ≈ $2–8** (67 passages, ~1–2k tokens each, one modern model); **full ~50-document run ≈ $15–60** depending on model + document length. Hard spending cap to be set by you before running.
- Nothing runs until you approve the cap + confirm document permission.

**B. API throughput — fresh bounded confirmation (your adjustment #3).** Consolidated Tier-3 measurements from this session: discovery ~13,900 rows/s (0 API); resolve ≈ 4.0 API calls/accepted case at ~25% accept; search latency ~7.6s, doc-list ~1.9s; download ~1–7.5 MB/s (environment-bound). A fresh bounded confirmation (~15 calls, **$0 incremental on the existing Tier-3 sub**) can re-measure on request. **No paid commercial tier will be activated without separate approval.**

**C. Bulk reprocessing / data relabel.** Not performed. Any legacy relabel would be a separate, approved, append-only migration.
