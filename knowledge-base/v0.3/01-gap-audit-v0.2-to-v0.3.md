# Deliverable 1 — v0.2 → v0.3 Coverage Gap Audit

**Version:** v0.3 Phase 1 · **Date:** 2026-10-16 · **Status:** audit (not content production)
**Purpose:** honest inventory of what the v0.2 knowledge bank *actually contains* vs. what the v0.3 scope requires — before large-scale content production. Preserves the v0.2 review-status discipline: **a scenario appearing in a list is not developed knowledge.**

> **Rule enforced here:** nothing is labeled Expert-Approved or Validated. The deepest status any record has reached is **Source-Verified** (detailed + cited, pending qualified expert review + administered competency testing).

---

## 1. Status legend
`⚫ Not Covered` · `🟡 Foundational` (overview only) · `🟠 Developing` (substantial draft, sources being verified) · `🔵 Source-Verified` (material assertions cited; awaiting expert review) · `🟢 Expert-Approved` · `✅ Validated` · `▪ N/A`

**No record in the bank is above 🔵 Source-Verified.**

---

## 2. What EXISTS in v0.2 (authored, human + machine)

### Deep playbooks — 🔵 Source-Verified (full A–L, JSON, decision tree, competency tests where noted)
| Playbook | Domain | Human (MD) | JSON | Tree | Tests |
|---|---|---|---|---|---|
| CE-KB-PA-ROOFHAIL-001 | Hail: replace vs repair | ✅ | ✅ | ✅ | ✅ |
| CE-KB-CODE-ROOFOL-001 | Ordinance & Law (roof) | ✅ | ✅ | ✅ | ✅ |
| CE-KB-PA-MATCH-001 | Matching / discontinued | ✅ | ✅ | ✅ | ✅ |
| CE-KB-DISPUTE-COSMETIC-001 | Cosmetic-only dispute | ✅ | ✅ | ✅ | ✅ |
| CE-KB-PA-WATER-001 | Water sudden-vs-seepage + S500 | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |
| CE-KB-PA-FIRE-001 | Fire whole-structure + valuation | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |
| CE-KB-PA-FIRESMOKE-001 | Smoke/soot migration | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |
| CE-KB-PA-MOLD-001 | Mold ensuing-loss + S520 | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |
| CE-KB-ENG-STRUCT-001 | Forensic/structural engineering | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |
| CE-KB-PP-CONTENTS-001 | Personal property/contents | ✅ | ⚫ pending | ⚫ pending | ⚫ pending |

**10 deep playbooks authored (human-readable).** Batch 1 (roofing, 4) is complete to the full file set; Batch 3 (interior, 6) has human-readable records + a combined PDF but **its JSON / decision trees / competency tests / source register are pending**.

### Framework & inventory artifacts — authored
| Artifact | Status |
|---|---|
| README (framework, honesty, ingestion contract) | ✅ |
| Loss×Property inventory (28 losses) | 🟡→extends in v0.3 |
| All-Losses Coverage Map (28 losses, foundational) | 🟡 Foundational for non-roofing |
| Coverage matrix (10 V3 dimensions) — Batch 1 scored | 🔵 for roofing; ⚫ elsewhere |
| Source register (Batch 1, 74 IDs) | 🔵 |
| Competency tests (Batch 1, 24 incl. adversarial) | 🔵 |
| V0.1→V0.2 correction log | ✅ |
| QC report (Batch 1, 15-point) | ✅ |
| Structured-records schema | ✅ |
| Research briefs (Batch 3: water/fire/smoke/mold/structural/contents + sub-streams) | captured in transcript; **not yet saved as source-register files** |

---

## 3. GAP ANALYSIS by category (what v0.3 requires, what's missing)

### A. Property types
- **Residential:** single-family, condo/HO-6, multifamily, manufactured, historic, log, vacant/under-construction, mixed-use — **⚫ mostly inventoried only.** Playbooks are peril-oriented, not property-type-oriented; property-specific extensions (condo master-vs-unit, landlord, manufactured-home) are **gaps**.
- **Commercial:** office, retail, restaurant, hotel, warehouse, manufacturing, medical, school, self-storage, auto, grocery, cold-storage, data center, high-rise, agricultural, builder's-risk — **⚫ Not Covered** as property-type playbooks; commercial appears only as notes inside peril playbooks.

### B. Building components (Deliverable 2 scope)
- **Roofing:** asphalt deep (🔵); **metal, tile, slate, wood shake, TPO/EPDM/PVC, modified bitumen, BUR, SPF, coatings, low-slope commercial** = **⚫ Not Covered** (hail playbook explicitly flags "don't apply asphalt rules to membranes" — the membrane knowledge itself is missing).
- **Envelope:** siding (vinyl/fiber-cement/wood/metal), brick/masonry, stucco/EIFS, stone, curtain wall, storefront, windows/doors, garage doors, trim, waterproofing — **⚫** (matching playbook touches siding; no component playbooks).
- **Interior:** drywall, flooring families (hardwood/LVP/tile/stone/carpet), cabinetry, countertops, millwork, ceilings — **🟡** (referenced in water/fire scope; no component-level playbooks).
- **Structural:** foundations (slab/pier-beam/deep), framing (wood/steel/concrete/masonry), trusses, connections — **🔵 at the forensic-engineering level** (CE-KB-ENG-STRUCT-001), but **no component-specific repair playbooks**.
- **MEP & specialty:** plumbing, HVAC (incl. rooftop/chillers/cooling towers), electrical/switchgear/transformers/generators, elevators, sprinkler/fire-suppression, refrigeration, commercial kitchen, industrial machinery, data/telecom — **⚫ Not Covered** (except water-source plumbing within the water playbook).

### C. Detached structures / exterior / landscaping (Deliverable scope — dedicated, not a footnote)
- Detached garages/sheds/barns/guest houses/carports; fences/gates; retaining walls; driveways/walkways/pavers/patios; **pools & spas** (shell/deck/coping/liner/equipment/enclosure); **trees/landscaping/irrigation**; outdoor kitchens/lighting/docks; commercial signage/parking/loading docks — **⚫ Not Covered.** Only referenced in the All-Losses map and the v0.2 inventory. **Major v0.3 gap.**

### D. Damage scenarios
- Deep: hail, wind-to-roof (partial), water (interior), fire, smoke, mold. 
- **⚫ Not Covered deep:** hurricane/CAT wind-vs-flood, tornado, flood/NFIP, freeze/burst, ice dam, snow-load/collapse, lightning/surge, equipment breakdown, electrical/mechanical, sewer backup, theft, vandalism, civil disturbance, vehicle/tree/falling-object impact, earthquake/earth-movement, explosion, sinkhole.

### E. Mitigation (separate from reconstruction)
- Water/fire/smoke/mold **mitigation** is embedded in the interior playbooks (Phase 1 sections). **⚫ Not a standalone mitigation library** with per-task knowledge (board-up, tarping, extraction, drying plans, equipment selection, containment, decon, shoring, temp utilities, debris).

### F. Reconstruction / trades
- Rebuild is addressed as Phase 2 in interior playbooks. **⚫ No trade-specific reconstruction playbooks** (demolition, framing, roofing install, MEP, drywall, flooring, cabinetry, paint, commercial build-out, permits/inspections, commissioning).

### G. Engineering
- **🔵** forensic/structural engineering playbook exists (cross-cutting). **⚫ Missing:** material/system/mechanism-specific engineering pathways beyond the overview (e.g., retaining-wall failure, balcony/deck failure, pre-engineered metal building, industrial structural, geotechnical deep-dive).

### H. Professional reports
- A **"Professional Reports & Evidence"** section was added to each Batch-3 playbook + the water retrofit. **⚫ No standalone Professional Reports Matrix** (Deliverable 4) with the required/recommended/optional decision framework, issuing authority, qualifications, timing, missing-report action, contradictory-report handling.

### I. Financial / coverage
- ALE appears as line items in fire/water. **⚫ No dedicated ALE library** (Deliverable 7). BI appears as a pointer in fire/commercial. **⚫ No dedicated BI/Extra-Expense library.** Recoverable depreciation, O&P, sublimits are covered within contents/roofing. Estimating (Xactimate operations) is **⚫**.

### J. Commercial-specific
- **⚫ Not Covered** as deep playbooks: BI/Extra-Expense, coinsurance/agreed-value/blanket/margin-clause, TI&B (in contents only), stock valuation (in contents only), commercial equipment/machinery, civil authority/ingress-egress/contingent-BI.

### K. Competency tests
- Only Batch 1 (24 tests) authored. **⚫ Batch 3 (interior) competency tests pending.**

### L. Sources
- Batch 1 source register authored (74 IDs). **⚫ Batch 3 consolidated source register pending** (research captured in transcript; must be saved). Standards (IICRC S500/S520/S700, NFPA 921, UL/ASTM/ACI/AISC) are **summarized, licensed — never fully verified**; most case pincites **secondary-sourced** (KeyCite outstanding).

---

## 4. Audit summary — the honest headline

| Dimension | Coverage today |
|---|---|
| **Deep, source-verified playbooks** | **10** (roofing/exterior hail-family; interior water & fire) |
| **Property types as playbooks** | ⚫ 0 (peril-oriented, not property-oriented) |
| **Building components as playbooks** | ⚫ ~0 (asphalt roof + structural-engineering overview only) |
| **Detached/exterior/landscaping** | ⚫ 0 (inventoried only) |
| **Deep damage scenarios** | ~6 of ~28+ |
| **Standalone mitigation library** | ⚫ 0 (embedded only) |
| **Trade reconstruction playbooks** | ⚫ 0 |
| **Professional Reports Matrix** | ⚫ 0 (per-playbook sections only) |
| **ALE / BI dedicated libraries** | ⚫ 0 |
| **Commercial deep playbooks** | ⚫ 0 |

**Bottom line:** v0.2 is **deep but narrow** — a strong, honest spine on roofing and interior water/fire, with the rest **inventoried, mapped, or embedded** but **not authored as source-verified knowledge.** v0.3 Phase 1 closes the *inventory* gaps (this batch); Phases 2–6 close the *content* gaps in prioritized batches.

---

## 5. Prioritized next (feeds the v0.3 production sequence)
1. **Finish Phase 1 inventory** (this batch): master taxonomy, scenario inventory + JSON, professional reports matrix, extended competency matrix.
2. **Complete Batch 3 supporting files** (JSON/trees/tests/source register) so the interior playbooks reach the full v0.2 file standard.
3. **Phase 2 deep playbooks (high-frequency residential gaps):** metal/tile/low-slope roofing; freeze/burst; sewer backup; **exterior/detached structures + pools**; **ALE library**.
4. **Phase 3 mitigation + reconstruction** standalone libraries.
5. **Phase 5 commercial** (BI/Extra-Expense, coinsurance, property-type playbooks).
6. **Remaining perils** (hurricane/flood, lightning/equipment breakdown, theft/vandalism, impact, earth movement) by frequency × severity.
