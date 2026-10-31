# Phase 0 — Final Acceptance Report

**Non-destructive throughout. No existing data modified; no paid API/LLM calls (the LLM comparison was run inline by the agent at $0, within the $60 cap); no bulk reprocessing; no migration.** Do not begin Phase 1 until these findings are reviewed.

---

## 1. Git reconciliation (your condition #4) — RESOLVED
- **Commit `bcd1069` = 14 files, 863 insertions, 0 deletions** (verified `git show --numstat`; every file a pure add; listed in `PHASE0_RESULTS.md`).
- `origin/master` already contains the **initial migration** (`5060ca7`, 500 files) — the GitHub repo is not empty. Local is **1 commit ahead, 0 behind** — a clean fast-forward.
- **I cannot reproduce "582 additions / 8 deletions" from any commit or diff in this repo** (my commits are 14/863/0 and 500/51,334/0). It does not correspond to my work. Likely sources: a different client's line-ending-normalized view, a staged/working-tree snapshot taken mid-edit, or the forked session's view. **Please confirm where that number was shown** so we can tie it out before relying on it.
- **Secret/PII scan of the 14 Phase 0 files: clean** (0 tokens, emails, phones, SSNs, addresses; the only `@` is the commit's `noreply@anthropic.com` attribution).

## 2. LLM-assisted extraction comparison (your condition #1) — $0, inline, PROVISIONAL
Regex pipeline vs independent LLM read of the **67-passage gold set**. **Both label sets are provisional — neither is SME-validated ground truth.**

| Metric | Result |
|---|---|
| Statement-type agreement (regex vs LLM) | **55%** |
| First-party **property** insurance content | **9%** (6/67) |
| **Off-target (contamination)** | **91%** — 49 non-insurance (securities, data-breach, accounting, construction), 12 liability/CGL/D&O |
| Regex misclassification + noise | **48%** |
| Worst regex types | ESTIMATE_FINDING 1/8, INSPECTION_OBSERVATION 0/3, ENGINEER_OPINION_UNSPECIFIED 0/3, COURT_PROCEDURAL_RULING 1/6 |
| Strong regex types | COURT_FINDING 6/6, POLICY_LANGUAGE 5/5, DOCUMENTED_OUTCOME 3/3 |

**Two findings, one bigger than the other:**
1. **Regex is NOT sufficient** on this content (55% agreement; several types near-zero) — confirms your condition #2 instinct. Surface patterns misfire: `$` amounts → ESTIMATE, "we have determined" (a going-concern accounting phrase) → ENGINEER_OPINION, "the most we will pay" → PROCEDURAL.
2. **The v1.3 bulk expansion is 91% contaminated** — this is the root cause, upstream of the classifier. The bulk-discovery filter keyed on FJC **nature-of-suit 110 "Insurance" + carrier-name**, which captures *all* insurance litigation (D&O, cyber, CGL) and admits non-insurance cases.

**Scope (verified):** contamination is specific to the **v1.3 20-case expansion**. The **359-case baseline (v1.0–v1.2.1) is clean** genuine property-damage litigation (roof/hail 300, water 130, fire 98, structural 67; RCV estimates; forensic inspections) — it passed the earlier contamination sweeps. The retrieval benchmark (run on that clean baseline) scored normally, consistent with this.

**Reproducible metered run:** `phase0/evaluation/` contains the harness and labels; a true independent metered API run (different model) needs `ANTHROPIC_API_KEY` set — est. **$1–8** for the 67 passages, far under the $60 cap. Not run (no key in this environment; I won't install SDKs or handle a pasted key).

## 3. Retrieval recall@10 analysis (your condition #3) — artifact, not a defect
- recall@10 ≈ 0.32–0.38 is a **benchmark-design artifact**: the bootstrap relevance predicate marks **137 issues "relevant"** to a hail question, so recall@10 is mathematically capped at ~0.07. Where relevant sets are realistic (1–20), recall is **0.50–1.00**.
- **Every miss has TF-IDF sim>0 (ranking), 0 vocabulary mismatches (sim=0)** — the retriever *does* surface relevant issues; it can't fit 137 into 10 slots.
- **Existing-architecture improvement tested:** domain-synonym query expansion → **no change (0.322→0.322)**, confirming vocabulary is not the cause.
- **Conclusion: do NOT recommend embeddings on this evidence.** Precision@5 is already 0.70 (hybrid) with perfect source-correctness. The correct next step is an **SME-defined, precision-focused relevance set** (a handful of truly-relevant issues per question), then re-measure — before any embeddings/infrastructure decision.

## 4. Gold-set validation status (your condition #2)
- `phase0/evaluation/GOLDSET_WORKSHEET.jsonl` — 67 passages, now carrying **both** provisional labels (pipeline/regex + agent-inline LLM) + a disagreement flag. **66 of 67 are HIGH-priority** for SME (disagreement or off-domain).
- `label_status` on every row: *"PROVISIONAL — neither regex nor LLM is ground truth; SME fills gold_label."*
- **Awaiting:** a qualified reviewer (public adjuster + attorney for legal findings; engineer for technical evidence) to fill `gold_label` + `sme_credential`. Then `eval_harness.score()` produces the **accuracy** baseline. **Consistency (98.9%) is NOT presented as accuracy** anywhere.

## 5. Final Phase 0 acceptance + implication for Phase 1 ordering
Phase 0 is complete and all conditions are met or honestly flagged. **The contamination finding changes the Phase 1 priority order**, and I am NOT acting on it without your approval:

- **NEW top priority (proposed P0/P1):** a **property-damage RELEVANCE GATE** for v1.3 acquisition — tighten discovery beyond NOS-110 (exclude D&O/cyber/CGL/securities signatures; require first-party property-damage signals) and re-filter the existing 20-case v1.3 set. This must precede extraction improvements, graph activation, and any scaling — otherwise we scale contamination.
- Extraction-classifier improvements should be measured on **clean, SME-validated property-damage** passages (the 359 baseline + re-filtered v1.3), not the contaminated v1.3 sample.
- Graph activation (0-5) and retrieval changes stay gated on clean data + SME relevance sets.

**Recommended decision:** approve a Phase-1 scope that starts with the **relevance-gate/contamination fix** (bounded, non-destructive: a new filter + a quarantine list, append-only — no deletion), then SME gold-set validation, then classifier/extraction work measured against it.
