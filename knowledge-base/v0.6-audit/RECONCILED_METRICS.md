# Reconciled Metrics & Case-Count Report

Authoritative clean set = the unique case folders currently on disk after all contamination passes. Every metric below is recomputed on THIS manifest (`AUTHORITATIVE_CASE_MANIFEST.csv`). Original records preserved; quarantine holds removed cases.

## Case count reconciliation
- **Authoritative clean cases: 359** (docket 334 + appellate-opinion 25).
- Path from 495: content/NOS/CGL/regulatory contamination removed; false-positives restored. Quarantine preserves all removed cases with an audit trail.

## The 453 outcome records — accounting
- Total harvested: **453** (one per docket at harvest time, before the final contamination removals).
- Map to the authoritative clean set: **334**.
- Belong to since-removed/quarantined cases (retain for audit, EXCLUDE from clean metrics): **119**.
- Clean-set disposition (pre pass-2 refinement): TERMINATED_UNCLEAR 108, SETTLED_OR_DISMISSED_W_PREJUDICE 107, PENDING 102, TERMINATED_DISMISSED_UNSPEC 8, DEFENDANT_JUDGMENT 5, PLAINTIFF_JUDGMENT 3, JUDGMENT_PARTY_UNCLEAR 1
- Unresolved (PENDING + *_UNCLEAR) remain unresolved until the pass-2 terminating-entry fetch is run.

## Recomputed metrics (on 359 authoritative cases)
| Metric | Value |
|---|---|
| Loss-type mix | roof_wind_hail 124, fire_smoke 78, water_plumbing 68, other_losses 40, cross_loss_legal 26, structural_foundation 19, commercial_bi 4 |
| Property type | unknown 170, residential 103, commercial 86 |
| **Genuine carrier/engineer conclusion extracted (attributed)** | **57 (16%)** |
| CASE_EXTRACTED strategy (= genuine conclusion) | 31 |
| TEMPLATE_ONLY (no genuine conclusion) | 328 |
| **Real damage photos (PART9 corrected, this set)** | **13037** across 233 cases |
| Carrier identification | NOT recomputed in v3 (carrier-name field dropped in attributed extraction) — LIMITATION, see remediation |

## Honest deltas vs the prior (pre-second-pass) report
- "478/432/363 clean" → **359** (further regulatory/cultural + attribution-driven removals).
- "200 CASE_EXTRACTED" (keyword) → **57 genuine attributed carrier conclusions** — the prior figure counted misattributed policy/allegation text.
- Photo count: the 44,347 raster figure was corrected to real photos in PART9; recomputed on this set = 13037.