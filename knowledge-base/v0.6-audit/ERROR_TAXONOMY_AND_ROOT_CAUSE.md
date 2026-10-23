# Error Taxonomy & Root-Cause Report

A structured account of every error class found across the two review passes, its root cause, how it was corrected, and the residual risk. Written so the failures are visible, not buried.

## Error taxonomy
| # | Error class | What it looked like | Example cases | Severity |
|---|---|---|---|---|
| E1 | **Statement misattribution** — non-carrier text labeled as a carrier/engineer conclusion | plaintiff allegations, policy/lease wording, court text presented as "carrier conclusion" | 14 (cooperation averment), 450 (policyholder's underpayment allegation), 470 (bad-faith agent-duty allegation), 465 (lease surrender) | **High** |
| E2 | **Surviving contaminants** — non-property documents in the set | environmental/EPA, NPS cultural-landscape, CGL third-party liability, opioid/dental/PI, securities/patent | 234, 167, 129, 488, 266, + the 71 CGL batch | **High** |
| E3 | **Loss-type-blind recommendations** — roof checklist applied to any loss | water/fire/structural claims told to "lift shingles / run HAAG test squares / ASCE-7" | 226, 234, 437, 470 (prior build) | **High** |
| E4 | **Scoring by field-presence, not relevance (self-grading)** | competency test returned 0 FAIL while scenarios were off-topic | all 20 (prior scorer) | **High** |
| E5 | **Damage-mechanism mismatch** — extracted text not about the claim's peril | roof terminology inside a fire case; "water" matching "air, land, and water" | 470, 234 | Medium |
| E6 | **Photo over-count** — scanned document pages counted as damage photos | 44,347 raster count vs ~18k real photos | corpus-wide | Medium |
| E7 | **Over-removal during cleanup** — aggressive sweeps quarantined genuine property cases | hurricane-roof flagged on "ERISA" noise; "dental" matched "acci-dental"; CGL sweep caught commercial-property cases quoting CGL terms | EAUX (172), 93, + restored set | Medium (caught & corrected) |

## Root causes
1. **Extraction had no speaker/statement-type model (E1, E5).** `sentences()` selected by conclusion-shaped keywords ("caused by", "deterioration", "it is our opinion") with zero awareness of *who* spoke or *what kind* of statement it was. A complaint's cooperation averment and a park-service deterioration note both matched.
2. **Contamination removal was deferred and incomplete (E2).** The NOS review ran on a partial slice; its removals were never executed before the audit was built. Keyword harvesting also pulled non-first-party litigation (CGL, regulatory) that property keywords ("water", "settlement", "reflecting pool") matched incidentally.
3. **Recommendations were keyed to the denial ground only, through a roof-built playbook (E3).** One roof-centric investigation list was applied to every loss type.
4. **The scorer measured presence, not meaning (E4).** PASS required only that a field was populated; it never checked attribution, relevance, mechanism, or factual trigger. This is the self-grading the execution rules prohibit, and it produced the false "0 FAIL".
5. **Photo classification used size only (E6).** A 1700×2200 CCITT page passed the ≥250×250 test.
6. **Cleanup thresholds were too blunt (E7).** `contam_score > property_word_count` and un-bounded keyword matches over-removed; corrected by strict first-party re-checks with word boundaries.

## Corrections applied
- **E1/E5:** attribution-aware extractor (`cl_intelligence_v2.py`) classifies each statement by type + speaker + source page; `carrier_position` keeps **only** genuine carrier/engineer conclusions, else `NOT_EXTRACTED` (`cl_synthesize_v3.py`).
- **E2:** content + NOS + CGL + regulatory/cultural sweeps; all removals quarantined with audit trails.
- **E3:** loss-type × denial-ground investigation matrix; grounds implausible for a loss type are flagged, not acted on.
- **E4:** semantic scorer — FAIL on misattribution, allegation/policy-as-conclusion, mechanism-mismatch, loss-type-mismatch, and generic-without-trigger.
- **E6:** encoding/colour/dimension classifier; real-photo count corrected.
- **E7:** strict first-party re-check + word-boundary regexes; genuine property cases restored.

## Residual risk (honest)
- **CGL-vs-commercial-first-party** separation is heuristic; a commercial property case quoting heavy CGL language may have been removed — the quarantine is retained for a human pass.
- **Attribution is still heuristic, not expert-verified.** The v2 classifier reduces misattribution but will have false negatives/positives; it is not a lawyer reading the document.
- **TEMPLATE_ONLY cases** (no genuine conclusion recovered) remain, mostly scanned reports needing OCR.
- **No capability is expert-validated.** Automated scoring is not independent expert validation.
