# Deliverable 10 — Extended Competency Matrix, Roadmap & v0.3 Phase-1 Batch Report

**Version:** v0.3 Phase 1 · **Date:** 2026-10-16
**Extends** the v0.2 10-dimension [coverage matrix](../coverage-matrix/coverage-matrix-v0.2.md) — does not replace it. Status legend as in the [gap audit](01-gap-audit-v0.2-to-v0.3.md). **Nothing is above 🔵 Source-Verified.**

---

## 1. Extended competency dimensions
The v0.2 matrix scored **10** dimensions (loss type · property type · component · technical issue · claim stage · jurisdiction · carrier dispute · evidence · recovery opportunity · action). v0.3 **adds** (per directive §15), to be scored per playbook as content is authored:
11. **Exterior / detached structure** 12. **Mitigation (standalone)** 13. **Reconstruction (trade)** 14. **Structural engineering** 15. **Required professional report** 16. **ALE / loss of use** 17. **BI / extra expense** 18. **Commercial property-type**

## 2. Coverage status by band (honest roll-up)
| Band | 11 Ext | 12 Mitig | 13 Recon | 14 Eng | 15 Report | 16 ALE | 17 BI | 18 Comm |
|---|---|---|---|---|---|---|---|---|
| Roofing/exterior (hail-family) | 🟡 | ▪ | 🟡 | 🟡 | 🔵¹ | 🟡 | ⚫ | ⚫ |
| Interior water & fire | ⚫ | 🔵² | 🔵² | 🔵 | 🔵¹ | 🟡 | 🟡 | ⚫ |
| Structural engineering | ⚫ | 🟡³ | 🟡 | 🔵 | 🔵¹ | ▪ | ▪ | ⚫ |
| Detached/exterior/landscaping | ⚫ | ⚫ | ⚫ | ⚫ | 🔵¹ | ▪ | ⚫ | ⚫ |
| Commercial property-types | ⚫ | ⚫ | ⚫ | ⚫ | 🔵¹ | ▪ | ⚫ | ⚫ |
| Remaining perils | ⚫ | ⚫ | ⚫ | ⚫ | 🔵¹ | ⚫ | ⚫ | ⚫ |

¹ Professional-reports **matrix** authored (Deliverable 4); per-playbook report sections exist for Batch-3 + roofing-via-retrofit. ² Phase-1 Mitigation / Phase-2 Rebuild split authored inside each interior playbook (not yet a standalone library). ³ Shoring-vs-rebuild split authored inside ENG-STRUCT.

**Overall:** depth 🔵 on **roofing hail-family + interior water/fire + structural-engineering + contents**; everything else is 🟡/⚫ and now **fully inventoried** (Deliverables 2–4). The matrix is extensible, not inflated — gaps are documented, not papered over.

---

## 3. Production roadmap (v0.3 Phases 2–6)
Per directive §18, with current state folded in. **Each phase = actual authored content + sources + coverage status + competency tests (not superficial fills).**

| Phase | Scope | Status |
|---|---|---|
| **1 — Inventory completeness** | gap audit + master taxonomy + scenario inventory + reports matrix + extended matrix | **✅ this batch (Deliverables 1–4, 10)** |
| **1b — Finish v0.2 file set** | Batch-3 JSON records, decision trees, competency tests, consolidated source register, QC | ⚫ pending |
| **2 — High-frequency residential** | metal/tile/low-slope roofing; freeze/burst; sewer backup; **ALE library**; **exterior/detached + pools/fences/trees**; **condo master-vs-unit** | ⚫ next |
| **3 — Mitigation + reconstruction** | standalone mitigation library (board-up/tarp/extraction/drying/containment/shoring/debris) + trade reconstruction playbooks | ⚫ |
| **4 — Engineering / complex structural** | retaining-wall, balcony/deck, pre-engineered metal, industrial, geotech deep-dive | ⚫ |
| **5 — Commercial & specialized** | BI/Extra-Expense library; restaurant/warehouse/grocery/hotel/high-rise property-types; coinsurance/agreed-value/blanket; equipment breakdown/refrigeration | ⚫ |
| **6 — Remaining loss × component** | hurricane/flood/CAT; lightning/surge; theft/vandalism/civil disturbance; vehicle/tree/falling-object impact; earthquake/earth-movement; explosion/sinkhole | ⚫ |

**Prioritization criteria (directive §18):** claim frequency × financial significance × technical/legal complexity × current knowledge weakness.

---

## 4. v0.3 PHASE-1 BATCH REPORT (required end-of-batch report)

**What was actually authored (this batch):**
- Deliverable 1 — **v0.2→v0.3 Gap Audit** (honest status of all 10 playbooks + 12 gap categories).
- Deliverable 2 — **Master Property & Component Taxonomy** (23 commercial + 16 residential property types; full roofing/envelope/interior/structural/MEP component inventory; dedicated detached/exterior/pool/landscaping category).
- Deliverable 3 — **Comprehensive Scenario Inventory** + the **12 acceptance-criteria scenarios worked** with per-axis mapping and explicit gap-flagging.
- **scenario-inventory.json** — machine-readable (validated).
- Deliverable 4 — **Professional Reports & Expert-Evidence Matrix** (20 report types × tier/authority/timing/limitations/missing-report action; lifecycle statuses; quality/contradiction analysis; preservation).
- Deliverable 10 — **this** extended competency matrix + roadmap.

**What was only inventoried (not yet authored as knowledge):** every ⚫ cell above — exterior/detached/pools/landscaping, low-slope/metal/tile roofing, envelope + interior + MEP components, condo master-vs-unit, ALE library, BI/Extra-Expense, commercial property-types, and the remaining perils (theft/vandalism/impact/hurricane/flood/lightning/earth-movement).

**What is source-verified:** the 10 existing deep playbooks (🔵) and the reports matrix framework. **What remains unverified:** standards (IICRC/NFPA/ASTM/ACI/AISC — licensed, summarized), most case pincites (secondary-sourced — KeyCite), Batch-3 structured artifacts (pending).

**What requires expert review (before any Validated status):** all 10 playbooks (roofing/engineer/attorney/CPA/building-official as applicable) + administered competency tests.

**Scenarios that remain uncovered (deep):** acceptance S4 (tree→fence/shed — mostly gap), S7 (commercial low-slope wind — near-total gap), S10 (pool/retaining-wall — gap), S5/S6/S11 commercial-financial layers (BI gap), S12 condo-structure (gap).

**Recommended next batch:** **Phase 1b** (finish Batch-3 JSON/trees/tests/source register to bring interior playbooks to the full v0.2 standard), then **Phase 2 Tier-1** (condo master-vs-unit + ALE library + exterior/detached+pools + low-slope/metal roofing + freeze/sewer-backup) — the combination that closes the most acceptance-criteria gaps per unit of effort.

---

## 5. Honesty statement (directive §20)
A comprehensive **inventory** (Deliverables 2–4) defines *what Claim Engine must know*. The **playbooks, verified sources, decision trees, and competency tests** establish *what it actually knows*. This batch delivered the former in full and advanced the latter to **10 source-verified playbooks**. The remaining content is produced progressively, in quality-controlled batches, with each gap documented rather than fabricated.
