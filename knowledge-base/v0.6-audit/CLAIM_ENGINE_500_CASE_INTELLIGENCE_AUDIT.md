# Claim Engine — 500-Case Intelligence Quality Audit (Final Report)

*Independent AI knowledge-quality audit · 2026-10-19 · v0.5 intelligence layer. Audit artifacts in `v0.6-audit/`. Original data preserved (PART 13 compliance); nothing overwritten.*

> **⚠️ SUPERSEDED COUNTS — read the Correction Report first.** This report was first written against a 478-case set that a reviewer correctly showed still contained contaminants, and against a competency test that under-counted failures. After correction, the clean set is **363 first-party property-damage cases**, and the competency re-test is **0/20 FAIL after fix (was 15/20 on honest re-score)**. The counts in sections 2–15 below that reference 478 are the pre-correction figures, kept for the audit trail; the authoritative post-correction numbers are in **`COMPETENCY_AND_CONTAMINATION_CORRECTION.md`** (the first section of this PDF). Loss-type distribution on the clean set: roof/wind/hail 124 · fire/smoke 78 · water/plumbing 72 · other 40 · cross-loss 26 · structural 19 · commercial-BI 4.

> **Audit stance:** this is not a progress report. Every number below was measured by inspecting the actual files; where the measured result contradicts a prior claim, the prior claim is corrected in the open, not hidden. "Derived" (templated) intelligence is never counted as "extracted" (case-specific). The outcome layer was still harvesting at report time (345/453 dockets); those figures are marked partial.

## 1. Executive assessment
The collection has been transformed into **genuinely useful, source-faithful intelligence in three areas — carrier-position, estimating, and engineering-conclusion extraction — and a sound, honest denial→action playbook framework.** Source traceability is excellent (129/130 claims verified to source, zero fabrications). **However, the system is not yet a working Claims Copilot:** investigation/strategy intelligence is 94% templated rather than case-learned; the image asset was overstated 2.4× (scanned pages counted as photos) and its labels are unvalidated; state-specific legal content is unpopulated; and there is no retrieval layer to query knowledge by claim problem. The strongest blockers are fixable from existing data. **Overall: a strong, honest evidence-and-framework foundation; not production-ready; ready for targeted correction and expert validation.**

## 2. Actual cases and documents verified
- **478 clean property-insurance cases** (started 495; **17 non-property contaminants removed** across 3 contamination passes — airline/COVID, securities, patent, copyright, trademark, antitrust, RICO, ERISA — see data-integrity log).
- Document inspection re-read every case's PDFs; traceability re-verified 50 stratified cases / 130 claims against source; images re-classified from raw encoding; 20 competency scenarios + 5 attorney packages executed as retrieval simulations.
- **Access limits noted:** only one evidence exhibit per case was originally harvested (not full dockets); ~148 cases are scanned reports needing OCR; outcome metadata harvested live (345/453 at report time).

## 3. Loss-type distribution (n=478)
roof/wind/hail **138** · fire/smoke **114** · water/plumbing **98** · other **53** · structural/foundation **45** · cross-loss legal **26** · commercial-BI **4**. Property type: 126 residential, 118 commercial, 234 unknown. Geography: **43 states**. Carriers: 24+ identified. *(Detail: `CASE_DIVERSITY_AND_COVERAGE_REPORT.md`.)* Weak: commercial-BI (4), and documented legal/decision content.

## 4. Evidence completeness statistics (content-verified)
| Evidence type | Cases | % |
|---|---:|---:|
| Genuine damage photos (≥5, **corrected**) | 330 | 69% |
| Real separable damage photos (total) | **18,443** | — |
| Carrier estimate / scope content | 150 | 31% |
| Text-detectable engineering report | 141 | 29%* |
| Denial-letter language | 98 | 21% |
| Conflicting experts | 48 | 10% |
| Judicial decision | 41 (+26 opinions) | 9% |
| Documented outcome (harvest 345/453) | ~104 favorable / 6 carrier (partial) | — |

*29% is a text floor — ~163 additional cases are scanned reports whose text didn't extract; true engineering-report presence is materially higher. Completeness tiers: 185 rich, 252 photos-only, 15 evidence, 26 thin.

## 5. Reusable intelligence records
- **478** per-case grounded intelligence records (`case_intelligence_records.jsonl`).
- **19** bespoke EXPERT narratives (case-specific carrier-vs-policyholder strategy).
- **478** reasoning records; **379** estimate-scope records; **18,443** indexed photos; **damage→scope** maps (base + favorable-outcome).
- **Honest coverage (EXTRACTED / case-specific):** Carrier-position **261**, Estimating **312**, Engineering **132**, Legal 46, Investigation **19**, Strategy **19**. The rest is DERIVED framework knowledge. *(Detail: `CASE_TO_INTELLIGENCE_COVERAGE.csv`.)*

## 6. Substantive claim-strategy playbooks
**8** denial→action playbooks (`denial_to_action_framework.jsonl`), all passing the anti-overreach tests (every one states when the carrier may be right; none promises a denial will be overturned; all flag attorney/expert triggers). Grounded in real standards (HAAG, ASTM D3161/D7158, ASCE 7, NOAA). Weakness: thin specific-case citations; no binding-vs-persuasive tagging. *(Detail: `AUDIT_PART10_PLAYBOOK_QUALITY.md`.)*

## 7. Source traceability results
50 stratified cases, **130 substantive claims tested → 129 PASS, 1 unverifiable (scanned source), 0 FAIL, 0 de-identification leaks.** Every tested extracted claim's text was located verbatim in its source PDF. **No invented evidence, no misattribution found.** *(Detail: `SOURCE_TRACEABILITY_AUDIT.csv`.)*

## 8. Engineering & image intelligence
Engineering conclusions extracted and attributed per case; carrier vs insured kept separate; court findings never conflated with report assertions. **Image correction is material:** real separable photos **18,443**, not 44,347 (the rest were scanned pages); labels are **context-derived, not visually validated**. Image set is usable for retrieval/expert review; **not** usable as ground-truth training labels without human validation. *(Detail: `AUDIT_PART9_IMAGE_ENGINEERING.md`, `IMAGE_CLASSIFICATION_AUDIT.csv`.)*

## 9. Legal & jurisdictional intelligence
National forensic/technical strategy is correctly universal; state-specific legal content is **flagged (VERIFY) but unpopulated** — no researched per-state rules. The system does **not** overreach (no district-court docket is presented as binding statewide law) but also does not yet *answer* state-law questions. *(Detail: `AUDIT_PART8_STATE_SPECIFIC_INTELLIGENCE.md`.)*

## 10. Competency test results (retrieval simulation)
**20 scenarios** (5 each: roof, fire, water, commercial/structural), retrieval **excluding each scenario's own case**. Across 240 capability checks: **185 PASS, 55 PARTIAL, 0 FAIL**; 3 well-supported-denial scenarios correctly returned "insufficient evidence to challenge." PARTIAL concentrates on state-law (VERIFY-only) and derived investigation steps. **Labeled a knowledge-base retrieval simulation — no deployed product, no held-out generalization claim.** *(Detail: `CLAIM_INTELLIGENCE_TEST_RESULTS.md` + `.jsonl`.)*

## 11. Attorney referral readiness
5 packages assembled. The KB reliably produces the **skeleton, evidence checklist, denial analysis, comparable-case intelligence, and VERIFY questions**; it correctly leaves active-claim facts (policy text, dollars, chronology, exhibits) as **[ACTIVE] fill-ins and does not fabricate them.** Status: **Partially implemented.** *(Detail: `ATTORNEY_REFERRAL_READINESS_TEST.md`.)*

## 12. Major weaknesses
Top blockers: (1) investigation/strategy 94% templated; (2) photo over-count + unvalidated labels; (3) no retrieval-by-problem index; (4) state-law unpopulated; (5) no pinpoint citations; (6) 45% of carrier-positions are grounds-list fallbacks (scanned-text loss). Full ranked list of 20: `AUDIT_PART11_TOP_20_GAPS.md`.

## 13. Corrections completed in this audit
- Re-classified all images; **corrected photo count 44,347 → 18,443** and produced `IMAGE_CLASSIFICATION_AUDIT.csv`.
- Verified traceability (0 fabrications) and de-identification (0 leaks).
- Separated EXTRACTED vs DERIVED intelligence honestly across all 478 cases.
- Produced the full audit set (PARTs 1–12) under `v0.6-audit/` without altering original data.
- (In progress) outcome harvest + pass-2 refinement to ground the "what-wins" layer.

## 14. Corrections remaining
Build the retrieval index (#3); attach page/exhibit citations (#5); OCR scanned reports to recover conclusions (#6/#19); populate state-law research for the 43 states (#4); wire playbooks to corpus case IDs (#16); human-validate an image-label sample (#2/#17); expand bespoke expert narratives beyond 19 (#1). 12 of 20 gaps are resolvable from existing data.

## 15. Recommended next development stage
**Stage A (existing data, ~weeks):** retrieval index + citations + OCR pass + outcome finalization + playbook↔case wiring → lifts Carrier/Estimating/Engineering to *Ready for expert validation*. **Stage B (new research/data):** state-law module + fuller-docket pulls (denial letters, paired estimates, decisions) + image-label validation. **Do not acquire more cases for volume** — the gaps are depth (OCR, legal research, fuller dockets), not count.

---

## Capability status summary
| Capability | Status |
|---|---|
| Source-faithful extraction (no fabrication) | **Ready for expert validation** |
| Carrier-position intelligence | **Partially implemented** (261 extracted / 217 fallback) |
| Estimating intelligence (scope, damage→scope) | **Partially implemented** |
| Engineering-conclusion intelligence | **Partially implemented** |
| Denial→action playbooks | **Partially implemented** (strong, under-cited) |
| Investigation intelligence (case-specific) | **Insufficient evidence** (19 real / rest templated) |
| Strategy intelligence (case-specific) | **Insufficient evidence** (19 real / rest templated) |
| Image/damage-photo labels for model training | **Insufficient evidence** (unvalidated labels) |
| State-specific legal intelligence | **Not implemented** (correctly flagged, not faked) |
| Outcome / "what-wins" grounding | **Partially implemented** (harvest in progress) |
| Attorney-referral package assembly | **Partially implemented** |
| Retrieval by claim problem | **Not implemented** (access layer missing) |
| Deployed Copilot reasoning product | **Not tested** (no deployed system; tests were KB retrieval simulations) |

*No capability is marked production-ready; none was expert-validated. All reports cite their methodology and data files for reproducibility (PART 13).*
