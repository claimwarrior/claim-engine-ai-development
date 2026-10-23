# PART 8 — State-Specific Intelligence Audit

**Question:** does the KB correctly separate **national forensic/technical strategy** from **state-specific legal/procedural requirements**, and does it avoid presenting a federal district-court decision as binding statewide law?

## What exists
| Element | Status | Where |
|---|---|---|
| Governing state (per case) | **PARTIAL** | `court` field on each case; the outcome harvest derives a 2-letter state from the CourtListener court id (stamped going forward) |
| Applicable court | **YES** | `court` (e.g. S.D. Tex., D. Colo.) + docket_number |
| Relevant statute / case | **WEAK** | only 2 named real authorities in the playbooks (El Dueño 10th Cir.; People's Trust v. Tracey Fla. 4th DCA) + 25 cross-loss appellate opinions with extracted holdings |
| Binding vs persuasive | **MISSING** | not tagged anywhere |
| Decision date | **PARTIAL** | opinions carry dates; playbook authorities do not |
| Policy-language dependencies | **PARTIAL** | playbooks flag endorsement/exclusion dependence ("check cosmetic endorsement"); not state-indexed |
| Jurisdictional limitations | **FLAGGED not RESEARCHED** | every playbook caveat says "Jurisdiction/policy-specific — VERIFY" |
| Verification status | **YES** | review_status + the standing "VERIFY" flag |

## The core finding (honest)
**The separation is architecturally correct but the state-legal layer is essentially UNPOPULATED.**
- **National forensic/technical strategy is correctly national.** HAAG test squares, ASTM D3161/D7158 wind ratings, ASCE 7 zone mapping, NOAA event verification — these are physics/standards, not law, and the KB treats them as universal. Good.
- **State-specific legal content is a placeholder, not a knowledge base.** The playbooks and case records uniformly flag "VERIFY state law" but contain **no researched state rules** — no per-state anti-concurrent-causation treatment, notice-prejudice rule, appraisal-clause scope, statutory bad-faith standard, or suit-limitation period. The system *knows it needs* state law (honest) but does not *have* it.

## Does it overreach? (the directive's key test)
**No.** No federal district-court docket in the corpus is presented as binding statewide authority. The ~453 district-court cases are treated as **examples/evidence flagged VERIFY**, not as law. The two named appellate authorities are real but **un-tagged for binding reach** — a gap, not an overreach. The system does **not invent** state rules; it leaves them as VERIFY fill-ins (correct behavior).

## Illustrative different-state / same-damage scenarios (EXAMPLES — require verification, NOT asserted rules)
The same hail-cosmetic-denial raises materially different legal questions by state, which the KB should route to research, e.g.:
- **TX**: anti-concurrent-causation clause enforceability + the TX appraisal-vs-coverage line.
- **FL**: statutory claims-handling deadlines + matching statute (§626.9744) + assignment-of-benefits history.
- **CO**: statutory bad-faith (§10-3-1115/1116) + notice-prejudice rule.
> These are flagged as **questions to verify per state**, not researched holdings. The KB today would surface the *question*, not the *answer*.

## Correction (identifies missing research — does not invent rules)
1. **Stamp `state` on every case/record** (data exists from the harvest's court→state map).
2. **Build a state-law research module** keyed to the states actually represented in the corpus (final list from the completed harvest / PART 2), covering per-state: concurrent-causation rule, appraisal scope, notice-prejudice, bad-faith standard, suit-limitation, matching — each as a researched, dated, binding-vs-persuasive-tagged record with VERIFY status until expert-reviewed.
3. **Tag the 2 named authorities + 25 appellate opinions** with court level + binding jurisdiction + date.

## Verdict
State-specific intelligence: **Not implemented (correctly flagged, not faked).** The national/state *separation* is sound and the system does not overreach, but the state-legal layer requires dedicated research — it cannot be synthesized from the forensic exhibits already collected. This is a research task, not a data-reharvest task.
