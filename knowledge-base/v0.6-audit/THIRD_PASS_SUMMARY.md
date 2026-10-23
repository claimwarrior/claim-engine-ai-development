# Third-Pass Record-Level Validation — Summary

*Response to the reviewer finding that even the attributed set still contained policy wording, deposition fragments, and indirect/owner statements mislabeled as carrier conclusions. This pass rebuilt the attribution classifier to catch those, revalidated every claimed conclusion, enforced 3-tier recommendations and hard-fail scoring, and separated source availability from reasoning accuracy in the holdout. Automated verification — explicitly NOT human expert review. Originals preserved; full trail retained.*

## The reviewer was right again
A strict classifier (policy-definition, payment-provision, deposition-Q&A, indirect-attribution, owner-observation detection **before** the carrier test) was built and tested against all 9 named cases — all 9 were confirmed defects and are now classified correctly (`NINE_CASE_DEFECT_INVESTIGATION.md`).

Across every conclusion-shaped sentence in the corpus, genuine carrier/engineer conclusions are a tiny minority; the bulk is policy wording and deposition/allegation text.

## Final honest numbers (authoritative set = 359 cases)
| Metric | Prior claims | **This pass** |
|---|---|---|
| Genuine carrier conclusion (attributed + mechanism-relevant) | 261 → 200 → 144 | **31** |
| (carrier-type sentences before mechanism filter) | — | 57 cases |
| TEMPLATE_ONLY / NOT_EXTRACTED | — | 328 |
| Real damage photos | 44,347 → 18,443 | 13,037 |
| Outcome records: in-set / removed-cases | — | 334 / 119 |

Validation of the prior 144: **31 confirmed genuine**, the rest demoted (policy wording, off-mechanism, deposition, owner, indirect, unclassifiable) — `CASE_144_ATTRIBUTION_VALIDATION.csv`.

## Competency re-test (semantic, hard-fail)
Only **8 scenarios** could be built — there are not 5 genuinely-grounded cases per loss category, which is itself an honest finding. 73 PASS / 21 PARTIAL / **2 FAIL** (scn8/case313: carrier-position + retrieval-relevance). Not forced to zero.

## Independent holdout (20 unseen) — source availability separated from reasoning
- **SERIOUS errors (invented/misattributed conclusion): 0**
- **Avoids inventing when none exists (correct NOT_EXTRACTED): 20 / 20**
- Source actually contains a carrier conclusion: **1 / 20**; identified where present: 1/1
- The limiting constraint is **source availability**, not reasoning — the strict extractor abstains correctly instead of fabricating. (`HOLDOUT_EVALUATION.md`)

## 3-tier recommendation (no default-to-challenge)
INSUFFICIENT EVIDENCE / CARRIER POSITION POTENTIALLY SUPPORTED / CHALLENGE SUPPORTABLE — conditioned on the loss mechanism, documented findings, grounds, and evidence; roof/storm testing language never used for fire/water/structural.

## Honest status
- The attribution-error class the reviewer identified is corrected; the honest genuine-conclusion base is **31 cases**, far below prior claims.
- On unseen data the system **does not invent or misattribute** (0 serious errors) — the single most important correctness property — but it produces usable end-to-end analysis only where the source document actually contains a carrier conclusion, which is rare in arbitrary first-party exhibits.
- **Not production-ready.** The binding lever is document-type-aware acquisition + OCR, then human expert validation of the 31 (and any recovered) genuine records.
- A minor classifier refinement (impersonal "the inspection revealed…" capture) is available and would modestly increase the genuine count above 31; this report uses the conservative completed-run numbers.
- **No capability is human-expert-validated. Automated scoring is not independent validation.**
