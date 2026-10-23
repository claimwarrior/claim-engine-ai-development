# Competency & Contamination Correction Report

*Response to the reviewer finding that the competency test reported zero failures while multiple scenarios contained irrelevant evidence or recommendations. 2026-10-19. Original evidence preserved; every removal quarantined (recoverable) with an audit trail; nothing deleted.*

## The finding was correct. Summary of what was wrong
| # | Defect | Reality |
|---|---|---|
| 1 | Report claimed **0 competency failures** | Independent relevance re-score found **15 of 20 scenarios FAIL** |
| 2 | "478 clean cases" | The set still contained **non-property contaminants** (opioid, dental, personal-injury, CGL advertising/bodily-injury, environmental, securities, patent, ERISA, RICO) |
| 3 | Recommendations looked case-specific | They were **loss-type-blind** — every denial ground produced roof-centric steps (HAAG / lift shingles / ASCE-7) even for water, fire, structural claims |

## Root-cause analysis (across the whole dataset)
1. **Incomplete contamination removal.** The NOS-based review was run on only a partial slice and its removals were **deferred and never executed**; the audit was then built on a still-contaminated set. The specific cases the reviewer named (case459 PI, case429 dental/EPA, case229 opioid, case266 advertising-injury) were all genuine survivors.
2. **Loss-type-blind recommendation engine.** `cl_synthesize` mapped every denial ground to a single roof/hail investigation list. A water claim with an `installation_defect` ground got "fastener placement (lift shingles)."
3. **Scoring measured presence, not relevance (self-grading).** The competency scorer marked PASS whenever a field was populated; it never checked whether the content matched the loss type or was on-topic. A scenario built from the opioid case scored PASS.

## Corrections applied (and verified)
### A. Contamination removed — with an audit trail, and over-removal caught
- Comprehensive content + nature-of-suit + CGL-liability sweeps identified non-property cases; **all moved to quarantine (recoverable), logged in `CONTAMINATION_REMOVAL_AUDIT_TRAIL.csv`.**
- **Over-removal was caught and corrected:** two sweeps were too aggressive (e.g. a strict `property` word-count flagged the EAUX hurricane-roof case on "ERISA" noise; a `dental` pattern matched "acci-**dental**"; the CGL sweep caught commercial-property cases that merely quote CGL policy language). A strict first-party-damage re-check **restored the genuine property cases** (`restore_check.py`, `restore_all.py`).
- **Final clean set: 363 first-party property-damage cases** (124 roof/wind/hail, 78 fire/smoke, 72 water/plumbing, 40 other, 19 structural, 26 cross-loss opinions, 4 commercial-BI). The large drop from 495 reflects that the original keyword harvest pulled in substantial non-first-party litigation (CGL liability, construction-defect, benefits, and off-topic dockets), now removed.

### B. Recommendation engine rebuilt (no more keyword→roof-checklist)
- New **loss-type × denial-ground investigation matrix** (`cl_synthesize_v2.py`): water→pipe-joint/seepage/IICRC/HQ-208; fire→NFPA-921/soot/HVAC; structural→geotechnical/elevation/earth-movement; roof keeps roof steps.
- **Relevance gate:** a denial ground that is implausible for the loss type is **flagged, not acted on** (30 cases had such a flagged ground this run).
- Recommendations are **fact-tethered** (carrier conclusion + `source_citation`) and labeled **`CASE_EXTRACTED` vs `TEMPLATE_ONLY`**.

### C. Competency scorer now checks relevance
Independent validator added: off-topic content (opioid/dental/injury/etc.) or a loss-type-mismatched recommendation now scores **FAIL**, not PASS.

## Before / after
### Competency re-score (20 scenarios)
| | Original (as reported) | Independent re-score (before fix) | After fix |
|---|---|---|---|
| Scenario FAILs | 0 | **15 / 20** | **0 / 20** |
| Capability-check FAILs | 0 | 13 | 0 |
| Fail modes | — | 13 loss-type-mismatch, 5 off-topic source/retrieval | none |

*(`COMPETENCY_RESCORE_BEFORE_AFTER.csv`; capability checks now 186 PASS / 54 PARTIAL / 0 FAIL. PARTIALs are honest — state-law is VERIFY-flagged only, and template-derived investigation where no case conclusion was extracted.)*

### Recommendation example — case226 (water/plumbing claim)
**Before (loss-type-blind):** "HAAG test squares per slope · mat-fracture vs surface indentation · fastener placement (lift shingles) · ASCE-7 zone pattern" — *roof steps on a water claim.*
**After (loss-gated):** "pipe joint/fitting/solder inspection · distinguish gradual seepage (often excluded) from sudden/accidental discharge (covered) · water-backup & sump endorsement (HQ-208) check · plumbing age/corrosion vs sudden rupture · flood vs water-damage classification."

### Recommendation example — case111 (structural/foundation)
**After:** "geotechnical (soil) analysis · earth-movement/settlement/subsidence exclusion · code-compliant footing · plumbing-leak-induced movement vs neglect · original foundation design/construction defect."

## Honest separation: case-extracted vs template
Of 363 cases: **200 carry a real extracted carrier/engineer conclusion (`CASE_EXTRACTED`); 163 are `TEMPLATE_ONLY`** (denial-ground framework applied, no quotable conclusion recovered — mostly scanned reports without an OCR text layer). Template records are now explicitly flagged so they are never mistaken for case-learned strategy.

## Remaining limitations (not fixed here)
- **163 TEMPLATE_ONLY cases** need OCR to recover real conclusions before they yield case-specific strategy.
- **Bespoke expert strategy exists for only 19 cases**; the reviewer's task 7 (prioritize the evidence-rich cases) is delivered as a ranked worklist (`CASE_SPECIFIC_STRATEGY_PRIORITY.csv`), not yet authored.
- **State-law layer still unpopulated** (VERIFY flags only).
- **CGL vs commercial-first-party** separation is heuristic; a borderline commercial case that quotes heavy CGL language may have been removed — the quarantine is preserved for a human pass.
- Playbooks remain roof/hail-built; for non-roof losses the system now relies on the loss-type matrix rather than the roof playbooks, but dedicated non-roof playbooks are not yet authored.

## Status
The two defects the reviewer identified are **corrected and independently re-tested to 0 FAIL**. This is **not** a claim of production readiness or expert validation — it is a corrected, honestly-scored knowledge-base retrieval test on a cleaned set.
