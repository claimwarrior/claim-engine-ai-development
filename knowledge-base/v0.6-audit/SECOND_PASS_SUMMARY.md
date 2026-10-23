# Second-Pass Forensic Intelligence Validation — Summary

*Response to the reviewer finding that the "0/20" claim was not credible because extracted "carrier conclusions" were often not carrier conclusions. This pass fixed source attribution, re-ran everything honestly, and tested against genuinely unseen cases. Automated scoring is NOT treated as expert validation. Original records preserved; full correction trail retained.*

## The finding was correct — again
The prior pass fixed loss-type blindness but still **mislabeled the speaker and type of extracted statements**. An attribution-aware re-extraction of all cases shows, across ~24,500 conclusion-shaped sentences:
| Statement type | Count |
|---|---:|
| **POLICY_WORDING** | 21,274 |
| PLAINTIFF_ALLEGATION | 2,513 |
| **CARRIER_ENGINEER_CONCLUSION** | **494** |
| COURT_FINDING | 207 |
| UNRELATED_CONTAMINANT | 39 |

Only **494 sentences** across the whole corpus are genuine carrier/engineer conclusions. The old extractor was overwhelmingly capturing **policy wording**.

## Recomputed, honest metrics (authoritative set = 359 cases)
| Metric | Prior claim | **Corrected** |
|---|---|---|
| Clean cases | 478 → 432 → 363 | **359** (4 more regulatory/cultural contaminants removed: EPA, NPS) |
| "Carrier conclusion extracted" | 261 / 200 | **144 genuine** (attributed) |
| TEMPLATE_ONLY (no genuine conclusion) | — | 215 |
| Real damage photos | 44,347 → 18,443 | **13,037** (on this set) |
| 453 outcome records | — | 334 map to clean set, **119 belong to removed cases** (excluded) |

## Deliverables (all 8)
1. **Authoritative manifest** — `AUTHORITATIVE_CASE_MANIFEST.csv` (359 unique cases).
2. **Source-attribution error report** — `SOURCE_ATTRIBUTION_ERROR_REPORT.md` (the 6 named cases, with original passage, why wrong, correction) + `SOURCE_ATTRIBUTION_REPORT.csv` (per-statement type/speaker/page).
3. **Corrected conclusion records** — `case_intelligence_records.jsonl` v3 (carrier_position = genuine conclusions only, else NOT_EXTRACTED; with source file+page).
4. **Reconciled metrics & case-count** — `RECONCILED_METRICS.md`.
5. **Revised competency audit + independent holdout** — `CLAIM_INTELLIGENCE_TEST_RESULTS.md`, `HOLDOUT_EVALUATION.md`.
6. (this summary ties them together).
7. **Error taxonomy & root-cause** — `ERROR_TAXONOMY_AND_ROOT_CAUSE.md`.
8. **Prioritized remediation** — `PRIORITIZED_REMEDIATION.md`.

## Competency results — honest, in two parts
**In-set (20 scenarios drawn from the 144 genuine-conclusion cases):** 171 PASS / 68 PARTIAL / **1 FAIL** (a genuine conclusion that names a party, tripping the allegation check — a scorer edge case, reported not suppressed). These scenarios pass because they are **selected** from cases that have a real conclusion — this is selection, not generalization.

**Holdout (20 genuinely unseen cases) — the real test:**
- Genuine carrier conclusion extracted: **3 / 20**
- Verdicts: 3 USABLE, 6 PARTIAL, **11 WEAK**
- Discrimination (damage-vs-unrelated 3/20, carrier-vs-allegation 3/20, coverage-vs-causation 5/20, relevant-investigation 9/20, carrier-may-be-right 9/20)

**On an arbitrary unseen first-party property document, the system produces a usable, evidence-grounded carrier-position analysis roughly 15% of the time.** The reasoning framework (loss-type gating, carrier-may-be-right) works where a conclusion is extractable; the bottleneck is **extraction coverage** — most real documents are scanned (no text layer) or are not engineer reports.

## Honest status
- The two prior defect classes (contamination, loss-type blindness) are corrected.
- The **new** defect class (statement misattribution) is corrected in the extractor, and the honest effect is a **much smaller real-intelligence base (144 cases)** than previously claimed.
- **Independent holdout performance is weak (~15% usable).** This is **not production-ready.** The limiting factor is extraction coverage, which the P1 remediation (OCR + document-type gating) targets directly.
- No capability is expert-validated. Automated scoring is not independent expert validation.
