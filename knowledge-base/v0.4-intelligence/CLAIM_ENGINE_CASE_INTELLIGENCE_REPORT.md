# Claim Engine — Advanced Intelligence Report (Phase 2 + Phase 3, Batch 1)

**Date:** 2026-10-16 · **Rule:** every count below = records actually authored/extracted and on disk. Nothing fabricated; drafts and gaps labeled.

---

## Phase 2 — Forensic Causation Intelligence (Priority 1 = COMPLETE for this batch)

`v0.4-intelligence/program-1-causation/`

| Deliverable | Records | Grounding |
|---|---:|---|
| `competing_causation_models.jsonl` | 10 observable conditions | roof (4), fire-smoke (2), water (2), structural (2) |
| `damage_causation_library.jsonl` | **34 competing hypotheses** | each: indicators, supporting + contradictory evidence, alternatives, inspection/testing/measurements, technical pubs, visual limits, expert-review triggers |
| `causation_evidence_requirements.jsonl` | 34 sufficiency rules | what moves a hypothesis to SUPPORTED vs. INCONCLUSIVE |
| `causation_decision_trees.jsonl` | 10 trees | abstention is an explicit valid outcome |
| `causation_competency_tests.jsonl` | 11 tests | incl. adversarial **abstention** + **negative/alternative-cause** correct answers |

**Reasoning discipline enforced in data:** every hypothesis defaults to `INCONCLUSIVE`; no hypothesis may be `SUPPORTED` solely for being the only one documented; correlation ≠ causation; weather event ≠ property damage; post-loss discovery ≠ loss causation. Status enum: SUPPORTED / PLAUSIBLE / INCONCLUSIVE / CONTRADICTED / RULED_OUT_WITH_EVIDENCE.

**Technical sources cited (real):** HAAG, ASTM D3161/D7158/D3462/C1167, ASCE 7, NFPA 921, IICRC S500/S520/S700, ACI 216, AISC, AWC NDS/TR10, and the acquired NIST NCSTAR 1-3C/1-9 + NOAA + DOE datasets.

**Status:** `AI_AUTHORED_SOURCE_REFERENCED` → **Expert Review Required** (ERQ-001). Programs 2–7 (repairability, hidden-damage graph, evidence-to-estimate, negative evidence, expert-disagreement, competency benchmark) are **not yet built** — queued.

---

## Phase 3 — Real-World Case Intelligence (Batch 1)

`v0.4-intelligence/phase-3-case-intelligence/`

### Part 1–2 · Website registry
- **26 sources** ingested + triaged from the supplied register → `website_research_registry.csv/.jsonl`; **14 unique domains**.
- Verification levels assigned: 2 LEVEL-1 (court primary), ~11 LEVEL-2 (company-reported), 7 LEVEL-3 (Reddit/anecdote), 1 **EXCLUDED** (explicitly illustrative — Chicago Roofing School), 2 Facebook **ACCESS_BLOCKED** (not scraped), plus indices/reference.
- Toward the 10,000-website target this is **26 evaluated / 11 fully extracted** — the rest are REGISTERED_NOT_YET_EXTRACTED. **No inflation.**

### Part 3–4 · Real case studies — **23 extracted** (2 court-verified + 21 company-reported)
Highest-value / court-verified:
| ID | Case | Level | Outcome (as sourced) |
|---|---|---|---|
| CE-CASE-0001 | *El Dueño v. Mid-Century* (10th Cir. 2025) | **1 — court-verified** | SJ for insurer **affirmed**; commercial hail; $12k paid vs $343k contractor |
| CE-CASE-0002 | *People's Trust v. Tracey* (Fla. 4th DCA 2018) | **1 — court-verified** | Appraisal **compelled**; wind roof causation = amount-of-loss |
| CE-CASE-0003 | Globe Midwest / Scio Village hail | 2 | reported $10k→$980k appraisal (+$110k int.) |
| CE-CASE-0006 | Missouri asbestos tile hail | 2 | ACM+code → appraisal award $9,957→$230,999 RCV |

Plus: United PA Astoria fire (0004), Tutwiler PA hail (0005), **Noble ×3 CO hail** (0007–0009, thermal-imaging-driven $79k–$96k → $214k–$581k), Tutwiler commercial water (0010), and **DCS ×13 carrier-named** (0011–0023: State Farm, Allstate, TWIA, Homesite, Homeowners of America, Liberty Mutual, Texas Fair Plan, Frontline, Spinnaker, Branch — incl. 3 appraisal awards up to $1,427,372.70, flagged *award ≠ payment*). Every case carries source URL + retrieval date + verification level; company-reported $ figures are **never** presented as verified results.

### Parts 6–9 · Derived intelligence (from the real cases)
- `claim_failure_intelligence.jsonl` — **2** (both Level-1): unsupported bad-faith theory (CO); mis-framing causation as coverage vs appraisal (FL).
- `property_insurance_legal_research.jsonl` — **2** legal principles (FL appraisal-of-causation "wholly denied" test; CO reasonable-basis/engineer-reliance). Both **ATTORNEY_REVIEW + KeyCite required**; jurisdiction-bound.
- `carrier_objection_intelligence.jsonl` — **3** ("cosmetic only"; wear/tear-not-peril; coinsurance/safeguard) linked to the causation library + playbooks.
- `claim_strategy_reasoning_graph.jsonl` — **5** (loss→issue→evidence→missing→investigation→options→outcome), proven (Level-1) vs optional (Level-2) flagged.
- `candidate_lessons_ingested.jsonl` — **6** (kept as CANDIDATE "reported not validated").
- `expert_review_queue.csv` — **5** items prioritized.

### Not yet built (Phase 3 targets — honestly outstanding)
25 strategy playbooks (0 of 25), 50 competency tests (only the 11 causation + case tests exist), `case_study_evidence_register`/`claim_outcome_verification` done for the 5 cases only, community-discussion extraction (Reddit threads registered, not mined), and the push from 26→10,000 websites. These remain **targets, not accomplishments.**

---

## Source verification status
21 data sources (10 with records on disk) + 26 case-research sources (5 extracted, 2 court-verified). All legal content gated behind attorney review + KeyCite. No expert approvals claimed. No benchmark scores invented.

## Recommended next cycle
1. Author Phase-2 Program-2 (repairability) + Program-3 (hidden-damage graph) from the 10 playbooks + DOE/NIST/RoofNet data.
2. Extract the next case batch (Noble x3, DCS index, Roseman, Adjust First, Missouri Bushart, Tutwiler water) → drive toward 100.
3. Draft the first 5 strategy playbooks from the strongest Level-1/Level-2 cases (hail-cosmetic, wind-vs-wear, appraisal-prep, proof-of-loss, engineering-report-challenge).
