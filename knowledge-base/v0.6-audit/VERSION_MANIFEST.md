# Authoritative Version Manifest

Identifies the ACTIVE (authoritative) artifacts vs SUPERSEDED ones, so there is one source of truth. Superseded files are retained for the audit trail, not for use.

## ACTIVE — authoritative (use these)
| Artifact | Role |
|---|---|
| `scratchpad/attribution.py` | **Strict statement-attribution classifier** (carrier-conclusion vs policy/allegation/deposition/owner/indirect/court/contaminant). The single source of attribution logic. |
| `scratchpad/cl_intelligence_v3.py` | Attribution-aware extraction (uses `attribution.py`), per-statement type + speaker + source page. |
| `scratchpad/cl_synthesize_v3.py` | Synthesis: carrier_position = genuine mechanism-relevant conclusions only, else NOT_EXTRACTED; loss-type-gated investigation; **3-tier recommendation** (INSUFFICIENT EVIDENCE / CARRIER POSITION POTENTIALLY SUPPORTED / CHALLENGE SUPPORTABLE). |
| `auto-extracted/case_reasoning_records_auto.jsonl` | Attributed reasoning (v3). |
| `auto-extracted/case_intelligence_records.jsonl` | Per-case intelligence (v3). |
| `v0.6-audit/AUTHORITATIVE_CASE_MANIFEST.csv` | The one authoritative case list. |
| `v0.6-audit/CASE_144_ATTRIBUTION_VALIDATION.csv` | Record-level validation of the prior 144 claims. |
| `scratchpad/cl_competency_test.py` | Semantic competency scorer (hard-fail rules). |
| `scratchpad/holdout_eval.py` | Holdout eval with source-availability separated from reasoning-accuracy. |
| **This second-pass / third-pass audit set** in `v0.6-audit/` | The authoritative audit. |

## SUPERSEDED (retained for trail, DO NOT use)
| Superseded | Replaced by | Why |
|---|---|---|
| `cl_intelligence.py` (v1), `cl_intelligence_v2.py` | `cl_intelligence_v3.py` + `attribution.py` | v1 keyword-only; v2 had no policy/deposition/indirect detection |
| `cl_synthesize.py` (v1), `cl_synthesize_v2.py` | `cl_synthesize_v3.py` | earlier versions lacked attribution + 3-tier recommendation |
| "478 / 432 / 363 clean" counts | **current authoritative count** (see RECONCILED_METRICS) | progressive contamination removal |
| "261 / 200 / 144 carrier conclusions" | **current genuine count** (strict classifier) | prior counts included policy wording / allegations |
| "44,347 photos" | real-photo count (PART9) then recomputed per set | scanned pages miscounted |
| First-pass "0/20 FAIL" and second-pass in-set numbers | this pass's semantic re-test | permissive scoring |

## Reproducibility
Recompute pipeline: `second_pass_cascade.sh` (reclass → image labels → `cl_synthesize_v3` → photo-scope → `reconcile` → semantic competency + rescore → `holdout_eval`), preceded by `cl_intelligence_v3.py`. Every contamination removal is logged (`CONTAMINATION_REMOVAL_AUDIT_TRAIL.csv`) and reversible (quarantine retained).

## Standing caveat
No count or capability here is human-expert-validated. Automated verification flags likely errors and recomputes honestly; it is not a lawyer or licensed adjuster reading each document. Expert validation of the surviving genuine set is the top remediation item.
