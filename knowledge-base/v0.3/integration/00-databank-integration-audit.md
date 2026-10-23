# Databank Integration Audit — Research Databank **v2.0 (10,000)** → Knowledge Bank v0.2/v0.3

**Version:** v0.3 Batch 1 · **Date:** 2026-10-16 · **Supersedes:** the v1.0 (1,550) audit — **v2.0 preserves all 1,550 v1 records + adds 8,450.**
**Inputs:** `Claim_Engine_Research_Databank_v2_10000.zip` (8 files) + existing v0.2/v0.3 knowledge bank.
**Discipline preserved:** databank records are **research assignments / empty skeletons, not verified playbooks**. Existing `CE-KB-*` IDs + review-status discipline **preserved, not replaced**.

---

## 1. What v2.0 actually contains (validated)

| File | Records | What it is | Honest status |
|---|---:|---|---|
| `02_scenario_research_backlog.csv` | **10,000** | research **questions** (36 loss mechanisms × 30+ property types × 242 components × 15 families) | **all `UNRESEARCHED`, `claim_ready=No`** |
| `04_playbook_skeletons.jsonl` | **10,000** | empty structured **templates** (1:1 with scenarios) | **all `TEMPLATE ONLY`, conclusions `NOT DETERMINED`** |
| `01/05 source registry` | **71** | publisher/catalog **entry points** (carried forward unchanged from v1) | **all `full_text_reviewed=No`** |
| `03_jurisdiction_research_backlog.csv` | **51** | state + DC legal-research **tasks** (unchanged) | **all `UNRESEARCHED`** |
| `07_coverage_summary.csv` | — | counts by loss mechanism | new in v2 |

**Integrity (passed):** 10,000 unique scenario IDs; skeletons 1:1 with scenarios; **all 1,550 v1 IDs preserved in v2** (continuity confirmed); only the original **1,550 carry source refs** (the 8,450 new scenarios have **no source ID** — by design, "not assigned without checking applicability").

**Expansion vs. v1 (this is what v2 fixes):**
- **Property types: 3 → 30+** — now includes **condominium unit (354) + condo common elements (351)**, apartment (346), duplex/triplex (381), townhouse (357), rental (357), seasonal (356), luxury (355), historic (335), manufactured (334), under-renovation (358), **plus the full commercial set** (grocery, warehouse, restaurant, mixed-use, self-storage, hospital, hotel, multifamily, high-rise, retail, medical, auto-repair, shopping-center, office, school, industrial-kitchen, agricultural). **Directly closes the v1 "only 3 property types" gap.**
- **Component families: 7 → 15; components: 62 → 242** — adds **MEP & systems (2,083), Pools & water features (451), Fences & site improvements (643), Detached structures (763), Trees & landscaping (163), Commercial operations (373)**.
- **Loss mechanisms: 15 → 36** — adds **earth movement/settlement, structural collapse, construction-related, equipment breakdown, explosion, theft & forced entry, vandalism, vehicle impact, tree impact, chemical/sewage contamination, lightning & surge, roof/envelope water intrusion**, etc.

> **Caveat the databank itself flags (and I confirm):** v2 contains **conceptual duplication** in its naming — e.g., *Fire direct flame* + *Firefighting water* + *Fire suppression water* all map to the fire foundation; *Flood* + *Flood and surface water*; *MEP* + *MEP and systems*; *Interiors* + *Interior finishes*. These are **merged** by the canonical mapping (below), with an audit trail — not silently deleted.

---

## 2. The 12-point integration analysis (directive §2)

### Quantitative backbone — **10,000 scenarios collapse to 24 foundational playbooks** (reuse model)
Every scenario mapped to a canonical `CE-KB-*` playbook ([master-research-registry.csv](master-research-registry.csv), 10,000 rows, 0 unmapped):

| | Count | % of volume |
|---|---:|---:|
| **→ existing authored playbooks (6)** | **3,204** | **32%** |
| **→ new foundational playbooks (18)** | **6,796** | **68%** |
| **Distinct foundational playbooks total** | **24** | — |

**1. Matching existing playbooks (3,204 scenarios → 6 authored):** WATER 758 · ENG-STRUCT 719 · FIRE 695 · FIRESMOKE 422 · MOLD 318 · ROOFHAIL 292. (Our other 4 authored playbooks — O&L, MATCH, COSMETIC, CONTENTS — apply as cross-cutting extensions, not primary loss mappings.)
**2. Extending existing playbooks:** the 3,204 span 30+ property types and 242 components — each is a **property/component extension** of the 6 foundational playbooks, not a new playbook.
**3. New playbooks required (6,796 scenarios → 18 new foundational):**

| New foundational playbook | Scenarios | Tier |
|---|---:|---|
| CE-KB-EXT-DETACHED-001 (detached/pools/fences/trees) | 924 | 1 |
| CE-KB-ALE-BI-001 (split: ALE + BI libraries) | 513 | 1 |
| CE-KB-PERIL-SNOWLOAD-001 | 437 | 2 |
| CE-KB-WATER-FREEZE-001 | 421 | 1 |
| CE-KB-PERIL-FLOOD-001 | 420 | 3 |
| CE-KB-WATER-SEWERBACKUP-001 | 418 | 1 |
| CE-KB-PERIL-TORNADO-001 | 348 | 3 |
| CE-KB-PERIL-LIGHTNING-001 (+surge) | 339 | 2 |
| CE-KB-PERIL-IMPACT-TREE-001 | 338 | 2 |
| CE-KB-PERIL-VANDALISM-001 | 326 | 2 |
| CE-KB-PERIL-EXPLOSION-001 | 323 | 3 |
| CE-KB-PERIL-WIND-001 | 322 | 2 |
| CE-KB-PERIL-IMPACT-VEHICLE-001 | 322 | 2 |
| CE-KB-PERIL-THEFT-001 | 320 | 2 |
| CE-KB-ENV-CONTAMINATION-001 | 318 | 3 |
| CE-KB-PERIL-HURRICANE-001 | 315 | 3 |
| CE-KB-MEP-EQUIPBREAKDOWN-001 | 293 | 2 |
| CE-KB-PERIL-ICEDAM-001 | 99 | 2 |

**4. Duplicate / overlapping scenarios:** the 10,000 IDs are unique, but v2 carries **naming-level conceptual duplication** (fire/water/MEP/interior variants) — **merged** to canonical foundations by the registry. ~32% of scenario volume collapses onto the 6 authored playbooks (massive legitimate reuse).
**5. Property types:** **largely resolved** — v2 adds 30+ types including condo unit + common elements (the acceptance-scenario S12 gap) and the full commercial set. Still-thin sampling: some specialty (data center, builder's-risk, log/mobile) not explicitly present.
**6. Building components:** **largely resolved** — 242 components across 15 families, including MEP, pools, fences, trees, detached structures. Our authored components remain a subset; the databank now defines the full component scope to build toward.
**7. Loss mechanisms:** **largely resolved at inventory level** — v2 adds the perils previously missing from both (theft, vandalism, vehicle/tree impact, explosion, equipment breakdown, earth movement/collapse, contamination, lightning/surge). None is yet **authored** (all are new foundational playbooks).
**8. Technical disciplines:** no new discipline vs. our specialist set; depth required increases in MEP, equipment, environmental/IH, and forensic accounting.
**9. Professional reports:** v2's per-scenario `potential_report` is consistent with our 20-type [Reports Matrix](../04-professional-reports-matrix.md); it adds scenario-level triggers at 10,000 scale (feed in as triggers; no new report types).
**10. State-specific research:** **51/51 UNRESEARCHED** (unchanged from v1). Large discrete gap (Batch 10).
**11. Records requiring clarification:** the naming duplication (merge/retire with audit trail per README); property-frequency weighting is a **sample, not a completeness proof**; 8,450 new scenarios have **no source anchor** yet (must discover sources per batch).
**12. Conflicts with architecture:** **none.** Separate namespaces (`RQ-*`, `SRC-*`, `LAW-*`, `PB-TEMPLATE-*`) — no `CE-KB-*` collisions. We **map**, not replace; `PB-TEMPLATE-*` not adopted as playbook IDs.

---

## 3. What this changes
- **Supersedes the v1 audit** — the master registry is now **10,000 rows** ([master-research-registry.csv](master-research-registry.csv)).
- **Reuse model at scale:** 10,000 scenarios → **24 foundational playbooks** (6 held = 32% of volume; 18 new = 68%). Authoring 24 foundational playbooks + property/component extensions covers the entire backlog — **not** 10,000 playbooks.
- **Priorities (directive §5/§15) now quantified by volume:** detached/exterior+pools (924), ALE/BI (513), freeze (421), sewer (418), snow (437), then the impact/theft/vandalism/equipment set (~300 each).
- **Source target:** 1,070+ verified sources; we hold ~145; the 71 entry-points are starting points, not progress.

## 4. Integration actions taken (this batch)
1. **Extracted + validated** v2 in an isolated directory (untrusted-data handling); 10,000-record integrity + v1 continuity confirmed.
2. **Regenerated the single [master research registry](master-research-registry.csv)** — all 10,000 scenarios mapped to 24 canonical `CE-KB-*` foundational playbooks with `mapping_status`, merging v2's duplicate naming. No parallel registry; no existing content altered; no skeleton promoted to a playbook.

## 5. Honest status after integration
- Verified playbooks produced from the databank: **0** (audit + mapping only).
- Scenarios registered + mapped: **10,000**. Sources verified from the 71: **0**. Jurisdictions researched: **0/51**.
- **Nothing** from the databank is represented as source-verified, expert-approved, or claim-ready.

See the [Batch-1 progress report](01-batch1-progress-report.md).
