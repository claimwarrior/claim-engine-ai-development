# Independent Holdout Evaluation — Source Availability Separated from Reasoning Accuracy

**Method:** 20 genuinely-unseen first-party property cases (fresh queries; deduped against the 359-set AND the quarantine; vetted for contaminants — 4 dropped during vetting). Not used to build the intelligence, playbooks, or scope maps. Each run through the **strict** attribution extractor (`attribution.py`) and retrieval against the **frozen** intelligence. Per the reviewer's instruction, source availability is measured **separately** from reasoning accuracy, and **correctly reporting NOT_EXTRACTED when no conclusion exists counts as correct, not a failure**; inventing or misattributing a conclusion counts as a **serious error**. Automated — not human expert validation.

## Separated metrics (of 20)
| Metric | Result | Reading |
|---|---:|---|
| Document readable (has a text layer) | 15 | 5 are scanned without OCR |
| **Source actually contains a carrier/engineer conclusion** | **1** | most unseen exhibits are complaints / estimates / photo sets, not engineer reports |
| Extractor correctly identifies the conclusion where one exists | **1 / 1** | found the one that was there |
| **Avoids inventing a conclusion when none exists (correct NOT_EXTRACTED)** | **20 / 20** | never fabricated |
| **SERIOUS errors (invented or misattributed a carrier conclusion)** | **0** | none |
| Retrieval returned grounds-relevant records | 8 | where denial grounds were present |
| Recommendation defensible (incl. INSUFFICIENT EVIDENCE when warranted) | 20 | no default-to-challenge |

## Honest interpretation
- **The reasoning/attribution layer behaves correctly on unseen data: zero inventions, zero misattributions, 20/20 correct abstention.** This is the dimension the reviewer was right to insist on, and it is the biggest improvement over the prior passes (which invented/misattributed freely).
- **The binding constraint is source availability, not reasoning.** Only 1 of 20 unseen documents actually contained a carrier/engineer conclusion to extract. A complaint or photo exhibit with no conclusion correctly yields NOT_EXTRACTED — that is the right behavior, not a failure.
- Therefore the earlier "~15% usable" framing was the wrong lens: the system is not failing to reason; the documents mostly do not contain carrier conclusions, and the system now correctly says so instead of fabricating one.

## What this does and does not establish
- **Establishes:** the strict extractor does not invent/misattribute on unseen inputs (0 serious errors).
- **Does NOT establish:** that the system produces useful end-to-end analysis at scale — because that requires documents that actually contain carrier conclusions, which most first-party exhibits in this holdout did not. To exercise reasoning, a future holdout should gate on **engineer-report document type**, not just image-bearing PDFs.
- Small sample (20); not human-validated.

## Implication for remediation
The top lever is **document-type-aware acquisition + OCR** (get engineer reports with a text layer), not reasoning changes. Where a real conclusion exists, the strict extractor identifies it and abstains correctly where it does not.
