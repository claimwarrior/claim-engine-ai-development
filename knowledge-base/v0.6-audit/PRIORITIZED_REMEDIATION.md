# Prioritized Remaining Remediation

Ranked actions to move Claim Engine from "cleaned + attributed + loss-type-aware" toward accurate, defensible, evidence-grounded intelligence. **Data?** = needs new data (N) or resolvable from existing (E). Effort S/M/L.

## P1 — blocks accurate case-specific intelligence
| Task | Why | Data? | Effort |
|---|---|---|---|
| **OCR the scanned reports** (the TEMPLATE_ONLY cases) | Most "no genuine conclusion" cases are scanned reports with no text layer; OCR recovers real carrier/engineer conclusions → converts TEMPLATE_ONLY to CASE_EXTRACTED | E | M |
| **Human expert validation of attributed conclusions** | The attribution classifier is heuristic; a qualified adjuster/attorney must confirm a sample before any "carrier conclusion" is trusted. Automated attribution ≠ expert validation | E | M |
| **Human review of the CGL/commercial quarantine** | The CGL-vs-commercial-first-party split is heuristic; recover any genuine commercial-property cases wrongly removed | E | S |
| **Attribution precision/recall measurement** | Quantify the v2 classifier's error rate against a hand-labeled sample so its reliability is known, not assumed | E | M |

## P2 — needed for the Copilot to function at claim time
| Task | Why | Data? | Effort |
|---|---|---|---|
| **Build the retrieval-by-problem index** | No index yet to look up by (loss × damage × denial × material × state); the data exists | E | M |
| **Re-extract carrier identification** | v3 dropped the carrier-name field; re-attach per case | E | S |
| **Author non-roof playbooks** (fire/water/structural/BI denial→action) | Playbooks are roof/hail-built; non-roof losses currently rely only on the investigation matrix | E | M |
| **Populate the state-law layer** | Only VERIFY flags exist; research per-state concurrent-causation, appraisal, notice-prejudice, bad-faith, suit-limitation for the states present | N (legal research) | L |
| **Add pinpoint exhibit citations** | v2 now stores file+page; extend to exhibit label + quote span | E | S |

## P3 — quality / depth
| Task | Why | Data? | Effort |
|---|---|---|---|
| **Validate image labels before any training use** | Damage/material tags are context-derived, not visually validated | E | M |
| **Expand bespoke expert narratives** beyond 19 | Use the `CASE_SPECIFIC_STRATEGY_PRIORITY` worklist (evidence-rich cases) | E | L |
| **Pass-2 outcome refinement** | Resolve the PENDING/UNCLEAR outcomes via terminating-entry fetch for the "what-wins" layer | E (API) | M |
| **Fuller-docket acquisition for new cases** | Per the standing rule, future harvests grab evidence + denial letter + both estimates + decision in one pass | N | M |

## Sequencing recommendation
1. **OCR pass** (P1) — unlocks the single biggest batch of real conclusions.
2. **Expert validation sample + attribution measurement** (P1) — establishes whether the attributed conclusions are trustworthy before building on them.
3. **Retrieval index + carrier re-extraction + non-roof playbooks** (P2) — makes the KB usable at claim time.
4. **State-law research** (P2) — the one genuinely data/research-limited item.
5. Depth items (P3) as capacity allows.

**Do not acquire cases for volume.** The gaps are depth (OCR, legal research, expert validation, fuller dockets), not count.
