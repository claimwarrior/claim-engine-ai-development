# PART 4 — Intelligence Structure & Retrievability Audit

**Question:** Can Claim Engine retrieve knowledge by the dimensions that matter in an active claim, and does each actionable record carry the fields needed to act? Assessed against the actual schemas in `v0.5-copilot-intelligence/`.

## Current record types (what exists)
| File | Grain | Role |
|---|---|---|
| `case_intelligence_records.jsonl` | 1 per case (478) | per-case grounded synthesis: carrier_position, policyholder_position, technical_disagreement, denial_grounds, evidence_gaps_to_fill, mapped_playbooks, damage/material_profile, scope_terms, next_action, attorney_review_flag, synthesis_level, review_status |
| `case_reasoning_records_auto.jsonl` | 1 per case | extracted de-identified reasoning sentences + detected grounds |
| `denial_to_action_framework.jsonl` | 8 playbooks | denial ground → factual questions → evidence checklist → technical investigation → possible responses → when-carrier-may-be-right → attorney-prep |
| `expert_narrative_records.jsonl` | 19 bespoke | case-specific carrier-vs-policyholder, transferable_lesson, should_avoid, mapped_playbooks |
| `damage_to_scope_map.jsonl` / `_favorable.jsonl` | aggregate | damage(+material) → estimate line-items by support + lift |
| `case_outcomes.jsonl` | 1 per case | documented disposition + nature_of_suit |

## Retrievability by the 15 required dimensions
| Dimension | Supported? | Via which field |
|---|---|---|
| Loss type | **YES** | `category` |
| Specific damage mechanism | **YES** | `damage_profile` (photo tags: hail/impact/water/fire/rot/wind…) |
| Denial reason | **YES** | `denial_grounds` (8 normalized grounds) |
| Building component | **PARTIAL** | inferred from `material_profile` + scope terms; no explicit component field |
| Material | **YES** | `material_profile` (asphalt_shingle/tile/metal/tpo/membrane/wood_framing…) |
| Property type | **YES** | `property_type` (commercial/residential) |
| Technical dispute | **PARTIAL** | `technical_disagreement` is free text, not a controlled facet |
| Carrier argument | **YES** | `carrier_position` + `denial_grounds` |
| Missing evidence | **YES** | `evidence_gaps_to_fill` / `recommended_investigation` |
| Expert methodology | **PARTIAL** | `expert_challenge` flag + expert records; not a structured methodology facet |
| Estimate disagreement | **PARTIAL** | `scope_terms` + `damage_to_scope_map`; disputed-line-item deltas not modeled per case |
| Claim stage | **NO** | not modeled anywhere |
| Governing state law | **WEAK** | `court` captured; no state-law tag or statute/case citation on records |
| Legal issue | **PARTIAL** | 25 cross-loss opinion holdings + `attorney_review_flag`; not faceted per case |
| Procedural risk | **PARTIAL** | `attorney_review_flag` + `expert_challenge`; not a structured risk list |

## The required relationship chain
**Denial reason → Technical issue → Evidence needed → Investigation → Possible response → Attorney prep** — **IMPLEMENTED** at the framework level: `denial_to_action_framework.jsonl` encodes exactly this chain for each of the 8 denial grounds, and every case record links in via `mapped_playbooks` + its own `denial_grounds` → `evidence_gaps_to_fill` → `next_action` → `attorney_review_flag`. This is the strongest part of the structure.

## The 12 required fields per actionable record — gap scan
| # | Required field | Status |
|---|---|---|
| 1 | Unique record ID | ✅ `record_id` (CI-/EN-/D2A-) |
| 2 | Applicable circumstances | ✅ category + damage/material profile + property_type |
| 3 | Triggering conditions | ✅ denial ground (framework) / detected grounds (case) |
| 4 | Required evidence | ✅ evidence checklist (framework) + evidence_gaps (case) |
| 5 | Supporting source citations | ⚠️ **PARTIAL** — links to `folder` + extracted sentences, but **no pinpoint page/exhibit citation** |
| 6 | Conflicting / limiting evidence | ⚠️ PARTIAL — framework "when carrier may be right" + expert records; thin on auto records |
| 7 | Recommended investigative action | ✅ next_action + recommended_investigation + playbook |
| 8 | Conditions where recommendation inappropriate | ⚠️ PARTIAL — framework + expert `should_avoid`; weak on auto records |
| 9 | Jurisdictional applicability | ❌ **WEAK** — court only; no state-law tag |
| 10 | Confidence / verification status | ✅ `synthesis_level` (FULL_GROUNDED / EXPERT) |
| 11 | Expert-review status | ✅ `review_status` (PENDING_EXPERT_REVIEW / ATTORNEY_REVIEW_REQUIRED) |
| 12 | Related cases & records | ⚠️ PARTIAL — `mapped_playbooks` links to framework; sparse case-to-case links |

## Verdict & what to change (without rebuilding the DB)
The structure is **organized around claim problems** (denial grounds, damage mechanisms, evidence gaps) and the denial→action→evidence→investigation→response→attorney chain is real — this satisfies the core intent. **Five concrete, additive fixes** (no rebuild; add fields/indexes to existing records):
1. **Add a `source_citations` field** — per extracted claim, store `{file, page}` (the image index already has page; wire it onto the reasoning sentence). Lifts field #5 from PARTIAL to YES.
2. **Add a `state` + `jurisdiction_note` tag** — derive `state` from the `court` id (already done in the outcome harvest) and stamp it on each case record; mark legal items "VERIFY state-specific." Lifts #9.
3. **Add a `claim_stage` enum** (inspection / estimate-dispute / denial / appraisal / litigation) derived from `dispute` + outcome. Closes the one fully-absent dimension.
4. **Add structured `limiting_conditions`** to auto records (pull the framework's "when carrier may be right" into each case by its grounds). Lifts #6/#8.
5. **Build a retrieval index** keyed on (category, damage_tag, material, denial_ground, property_type, state) → case/record IDs, so the Copilot can look up by problem, not docket number. This is the missing access layer; the data to populate it already exists.

**Preserve:** all current records, the playbook framework, the damage→scope maps, the expert narratives — they are sound; the fixes are additive indexing + 3 new fields.
