# Deliverable 3 — Comprehensive Scenario Inventory

**Version:** v0.3 Phase 1 · **Date:** 2026-10-16
**Purpose:** the multidisciplinary reasoning layer — how one real claim activates **multiple** knowledge records across *loss × property × component × specialist × mitigation × reconstruction × report × coverage × financial × action*. This inventory (a) defines the reasoning model and (b) works the **12 v0.3 acceptance-criteria scenarios**, mapping each to the playbooks it invokes and **explicitly flagging gaps rather than fabricating conclusions**.

> **Honesty rule (directive §19/§20):** where the underlying knowledge is not yet source-verified, the scenario **names the gap**. ✅ = authored source-verified playbook exists · ◻ = **GAP** (inventoried only, not yet authored).

---

## 1. The scenario-reasoning model

For any claim, Claim Engine should traverse these axes and surface a **consolidated, evidence-cited recommendation** (never auto-asserting entitlement):

```
PROPERTY (type, occupancy, ownership, form/endorsements)
  → CAUSE(S) OF LOSS (physical mechanism; covered-cause determination; alternatives)
    → AFFECTED COMPONENTS (visible + concealed + adjacent assemblies)
      → INVESTIGATIONS & REPORTS (which professionals/tests; what's missing)
        → MITIGATION (emergency/remediation — Phase 1)
          → RECONSTRUCTION (rebuild/repair-vs-replace — Phase 2)
            → COVERAGE (grants, limits, sublimits, exclusions, deductibles; VERIFY)
              → FINANCIAL (ALE / loss of rents / BI / extra expense; recoverable depreciation; O&P)
                → NEXT-BEST ACTIONS (into existing Assembly Line tasks; specialist escalation)
                  → GAPS & PROFESSIONAL-REVIEW NEEDS (what cannot yet be concluded)
```

**Reuse:** each component/peril resolves to a **foundational playbook** (built once) + a thin **property extension**. The scenarios below show the invoked set.

---

## 2. The 12 acceptance-criteria scenarios (worked)

### S1 — Hail: asphalt roof + detached garage + gutters + pool enclosure
- **Playbooks invoked:** ✅ CE-KB-PA-ROOFHAIL-001 (roof) · ✅ CE-KB-PA-MATCH-001 (matching) · ✅ CE-KB-CODE-ROOFOL-001 (code) · ◻ detached-garage (Other Structures) · ◻ gutters/soft-metal component · ◻ **pool enclosure** (Part 3).
- **Reports/evidence:** NOAA/HailTrace; per-slope test squares; soft-metal collateral (helps garage + gutters + enclosure); roof-measurement.
- **Mitigation/reconstruction:** minimal mitigation; rebuild = roof + enclosure + gutters.
- **Coverage:** Dwelling (roof), **Coverage B** (detached garage, enclosure — VERIFY), matching, O&L; separate wind/hail % deductible.
- **Financial:** full-roof + matching (same dollars) + O&P + recoverable depreciation; detached-structure recovery.
- **GAPS:** detached-structure, gutter-component, and pool-enclosure playbooks ◻ — the roof is covered deep; the exterior items are **inventoried only**.

### S2 — Kitchen fire: smoke migration + structural + firefighting-water + ALE
- **Playbooks:** ✅ CE-KB-PA-FIRE-001 · ✅ CE-KB-PA-FIRESMOKE-001 · ✅ CE-KB-ENG-STRUCT-001 (fire-weakened framing) · ✅ CE-KB-PA-WATER-001 (firefighting water) · ✅ CE-KB-PP-CONTENTS-001 · ◻ **ALE library** · ◻ HVAC-contamination component · ◻ cabinetry/kitchen component.
- **Reports:** fire incident report; O&C (if disputed); **CIH soot-migration**; structural engineer; habitability statement (ALE).
- **Mitigation/reconstruction:** board-up, soot cleaning, HVAC cleaning, water drying (Phase 1); kitchen + finish rebuild (Phase 2).
- **Coverage:** fire peril; smoke = direct physical loss (tested); O&L; ALE.
- **Financial:** whole-structure scope, mitigation (little/no deprec), rebuild RCV + recoverable depreciation, ALE.
- **GAPS:** dedicated ALE ◻, HVAC-component ◻ — fire/smoke/structure/water/contents covered deep.

### S3 — Plumbing leak: plumber report + moisture investigation + mitigation + reconstruction
- **Playbooks:** ✅ CE-KB-PA-WATER-001 · ◻ interior flooring/drywall component repairability · ◻ cabinetry.
- **Reports:** **plumber report + preserved failed component**; moisture map/dry logs; CIH if Cat 3.
- **Mitigation/reconstruction:** extraction/drying/antimicrobial (Phase 1); drywall/flooring/cabinetry rebuild (Phase 2).
- **Coverage:** sudden-vs-seepage; failed-part excluded, ensuing covered; water sublimit (VERIFY).
- **Financial:** mitigation invoice + rebuild RCV + recoverable depreciation + ALE if uninhabitable.
- **GAPS:** component-level flooring/cabinetry repairability ◻ — the water coverage/mitigation is deep.

### S4 — Tree falls on home + fence + detached shed
- **Playbooks:** ◻ **falling-tree/impact** peril · ◻ roof/structural component (partial via ENG-STRUCT ✅) · ◻ **fence** (Part 3) · ◻ **detached shed** (Coverage B) · ◻ **tree/debris removal**.
- **Reports:** arborist (tree condition/removal); structural engineer (impact to dwelling); photos.
- **Coverage:** dwelling (tree-into-building), Coverage B (shed/fence — VERIFY), **tree-removal sublimit** (often only if it hits a covered structure).
- **GAPS:** **almost entirely ◻** — falling-object peril, fence, detached shed, and tree-removal are inventoried only; only structural-impact assessment is covered (ENG-STRUCT ✅). **Honest: this scenario is not yet deeply supported.**

### S5 — Commercial warehouse fire: structural + equipment + inventory + BI
- **Playbooks:** ✅ CE-KB-PA-FIRE-001 (partial — residential-weighted) · ✅ CE-KB-ENG-STRUCT-001 · ◻ **commercial property-type (warehouse)** · ◻ **equipment/machinery** · ◻ **stock/inventory** (partial via CONTENTS ✅ commercial notes) · ◻ **Business Interruption library**.
- **Reports:** O&C; structural engineer; equipment-failure analysis; **forensic accounting (BI)**; inventory verification.
- **Coverage:** commercial fire; BPP; stock; **BI/Extra Expense**; O&L period-of-restoration.
- **GAPS:** **BI library ◻, commercial equipment ◻, warehouse property-type ◻** — fire/structure covered; the commercial financial + equipment layers are the gap.

### S6 — Restaurant water loss: emergency mitigation + kitchen reconstruction + BI
- **Playbooks:** ✅ CE-KB-PA-WATER-001 · ◻ **commercial kitchen equipment** · ◻ **restaurant property-type** · ◻ **BI library**.
- **Reports:** plumber; dry logs; equipment diagnostics; **forensic accounting (BI)**.
- **Coverage:** commercial water; BPP; equipment; BI/Extra Expense.
- **GAPS:** BI ◻, commercial-kitchen-equipment ◻, restaurant property-type ◻ — water mitigation deep.

### S7 — Windstorm: commercial low-slope roof + rooftop mechanical
- **Playbooks:** ◻ **low-slope/single-ply roofing** (explicitly flagged: "don't apply asphalt rules") · ◻ **rooftop HVAC/mechanical** · ◻ commercial property-type · partial wind via roofing-family research.
- **Reports:** roofing consultant (membrane); infrared/moisture survey; HVAC assessment.
- **Coverage:** wind; wind-driven-rain; equipment.
- **GAPS:** **low-slope roofing ◻ and rooftop-mechanical ◻** — this is a near-complete gap; the asphalt playbook does **not** transfer.

### S8 — Foundation: conflicting engineering reports + earth-movement exclusion
- **Playbooks:** ✅ CE-KB-ENG-STRUCT-001 (earth-movement/ACC, *Bibeau*, Daubert, carrier-report-bias) · ◻ foundation-repair component.
- **Reports:** independent + carrier structural/geotech; the **draft/peer-review chain**.
- **Coverage:** **earth-movement exclusion + ACC**; covered-triggering-peril (plumbing leak) carve.
- **Financial:** structural scope where a covered peril caused it; engineering fees.
- **GAPS:** foundation-repair-component ◻ — the engineering/coverage analysis is deep (ENG-STRUCT ✅).

### S9 — Theft / vandalism: police report + damaged/missing property
- **Playbooks:** ◻ **theft peril** · ◻ **vandalism peril** · partial contents via CONTENTS ✅ (sublimits/mysterious-disappearance/proof-of-ownership).
- **Reports:** **police report + report number** (a theft claim with none is a gap); proof of ownership.
- **Coverage:** theft sublimits; vacancy (vandalism); mysterious-disappearance (scheduled).
- **GAPS:** theft/vandalism peril playbooks ◻ — contents valuation/sublimits/proof covered deep (CONTENTS ✅).

### S10 — Swimming pool / retaining-wall damage: specialized investigation
- **Playbooks:** ◻ **pool** (shell/deck/equipment/enclosure) · ◻ **retaining wall** (partial via ENG-STRUCT ✅).
- **Reports:** pool contractor; geotechnical/structural (retaining wall).
- **Coverage:** Other Structures; freeze/impact/structural-movement; equipment-breakdown (pool equipment); **many exclusions**.
- **GAPS:** **pool ◻ and retaining-wall-component ◻** — only general structural engineering applies.

### S11 — Hotel fire: temporary closure + restoration + BI
- **Playbooks:** ✅ CE-KB-PA-FIRE-001 · ✅ CE-KB-PA-FIRESMOKE-001 · ◻ **hotel property-type** · ◻ **BI/extended-period library**.
- **Reports:** O&C; CIH; **forensic accounting (per-room downtime)**.
- **Coverage:** commercial fire; **BI + Extended Business Income**; civil authority if access barred.
- **GAPS:** BI ◻, hotel property-type ◻ — fire/smoke covered deep.

### S12 — Condo water loss: unit policy + association master policy + repair responsibility
- **Playbooks:** ✅ CE-KB-PA-WATER-001 · ◻ **condo master-vs-unit (R04/R05)** — the determinative coverage structure.
- **Reports:** plumber; the **condo declaration/bylaws** + both policies.
- **Coverage:** **HO-6 "walls-in" vs. association master (bare-walls / all-in / original-spec)**; loss assessment; who repairs what.
- **GAPS:** **condo master-vs-unit ◻** — the single most important missing piece for this scenario; water mitigation is deep but the **coverage-responsibility split is not yet authored**.

---

## 3. Acceptance-criteria scorecard (honest)
| # | Scenario | Deep coverage | Gap(s) |
|---|---|---|---|
| S1 | Hail multi-structure | roof ✅ | detached/gutter/pool-enclosure ◻ |
| S2 | Kitchen fire | fire/smoke/struct/water/contents ✅ | ALE ◻, HVAC ◻ |
| S3 | Plumbing leak | water ✅ | flooring/cabinetry component ◻ |
| S4 | Tree→home/fence/shed | structural-impact ✅ | **mostly ◻** |
| S5 | Warehouse fire | fire/struct ✅ | **BI ◻, equipment ◻, commercial ◻** |
| S6 | Restaurant water | water ✅ | BI ◻, kitchen-equip ◻ |
| S7 | Commercial low-slope wind | — | **near-total ◻** |
| S8 | Foundation / conflicting reports | engineering ✅ | foundation-repair ◻ |
| S9 | Theft/vandalism | contents ✅ | theft/vandalism peril ◻ |
| S10 | Pool / retaining wall | — | **pool ◻, retaining-wall ◻** |
| S11 | Hotel fire | fire/smoke ✅ | BI ◻, hotel ◻ |
| S12 | Condo water | water ✅ | **condo master-vs-unit ◻** |

**Headline:** the architecture **reasons correctly across disciplines** (it maps each scenario to the right component/report/coverage/financial axes), but **coverage depth is uneven** — strong on roofing hail-family and interior water/fire; the **exterior/detached, low-slope-commercial, BI, ALE, condo-structure, and remaining-peril** layers are the authored-knowledge gaps. These are the **Tier-1/Tier-2 build priorities** (see [taxonomy §Part 4](02-master-property-component-taxonomy.md) and the [roadmap](05-competency-matrix-and-roadmap.md)).

---

## 4. Machine-readable
See [scenario-inventory.json](scenario-inventory.json) — the 12 scenarios + the foundational-playbook reuse map + per-axis status, consumable by the Recovery Opportunity Engine.
