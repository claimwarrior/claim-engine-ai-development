# PART 10 — Claim Strategy Playbook Quality Audit

Audited: the 8 playbooks in `v0.5-copilot-intelligence/denial_to_action_framework.jsonl` against the 10 required criteria. Each is a `denial_to_action` record with applies_when, evidence_triggers, factual_questions, evidence_checklist, technical_investigation, possible_responses, when_carrier_may_be_right, escalation_options, attorney_preparation, source_cases_and_authority, caveat.

## Scorecard (✅ met / ⚠️ partial / ❌ missing)
| Criterion | COSMETIC | WEAR-TEAR | PREEXIST | EXPERT-METH | WIND-INSUF | INSTALL | MAINT | EXCL-CAUSE |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 Triggering situation defined | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2 Recommendation evidence-supported | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3 Relevant historical cases cited | ⚠️ | ✅ | ⚠️ | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |
| 4 Necessary evidence identified | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 5 Competing explanations considered | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 6 Procedural/legal risks flagged | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 7 Operationally practical | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 8 Does NOT assume carrier always wrong | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 9 Does NOT promise denial overturned | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 10 Flags when expert/attorney required | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

## Strengths (verified)
- **Criterion 8 & 9 — the honesty-critical ones — pass on all 8.** Every playbook carries an explicit `when_carrier_may_be_right` (e.g. WEAR-TEAR: *"Where the roof is genuinely at/near end of life… wear/tear may be the correct cause — an unsupported storm theory burns credibility"*) and a `caveat`: *"Decision-support only; AI organizes + flags, does not make legal determinations. Jurisdiction/policy-specific — VERIFY."* None promises a denial will be overturned.
- **Grounded in recognized standards**, not marketing: HAAG functional test squares, ASTM D3161/D7158 wind ratings, ASCE 7 zone mapping, NOAA event verification.
- **Attorney/expert triggers present on all 8** (`attorney_preparation` + escalation_options).
- Two citations are **court-verified real authority**: *El Dueño* (10th Cir.) and *People's Trust v. Tracey* (Fla. 4th DCA).

## Weaknesses (honest)
1. **Criterion 3 is the soft spot (⚠️ on 4 of 8).** Citations mix *real* cases (El Dueño, People's Trust v. Tracey, CASE01, CASE03) with **internal framework IDs** (CE-PB-02, DCL-COND-ROOF-001) and **aggregate counts** ("~208 cases in library"). The aggregate counts are honest frequency references, but **specific per-playbook case citations are thin (1–3 named cases each)** — even though the corpus now has 478 cases tagged by denial ground that *could* be cited directly (198 maintenance, 146 installation, 236 excluded-cause, etc.).
2. **No binding-vs-persuasive distinction** on the two real authorities (ties to the PART 8 state-law gap) — a 10th-Cir. or Fla-DCA holding is cited without stating its jurisdictional reach.
3. The internal IDs (CE-PB-, DCL-COND-, CC-STD-) reference an earlier knowledge layer; a reader can't resolve them to a source without the v0.3/v0.4 index.

## Correction (data exists — no new cases needed)
- **Wire each playbook to its supporting corpus case IDs**: for each denial ground, attach the list of CI-/EN- case IDs whose `denial_grounds` include it (the join is already computable from `case_intelligence_records.jsonl`). Turns "~208 cases" into 208 resolvable citations. *(Queued as an additive fix, not a rebuild.)*
- **Add `binding_or_persuasive` + `jurisdiction` tags** to the two named authorities; mark everything else VERIFY.

## Verdict
Playbooks: **Partially implemented → strong.** Structurally complete and honest (all 10 criteria met or partial; the two anti-overreach criteria fully met), grounded in real standards; the only material gap is **thin specific-case citation**, which existing data can fix. No playbook was found to rest on an unsupported marketing narrative, an isolated allegation, or a promise to overturn a denial. **None rejected; none downgraded for overreach.**
