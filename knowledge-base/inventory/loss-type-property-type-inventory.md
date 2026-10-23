# Loss-Type × Property-Type Knowledge Inventory

**Version:** v0.2 · **Updated:** 2026-10-16 · **Status:** scope inventory (draft)
**Purpose:** Define the *full* knowledge-development scope so the bank is never mistaken as "complete" after the first 13 playbooks. This is the research map, not the research. It identifies every applicable loss × property category, marks current coverage, and sets a frequency/impact-driven production order.

> **Governing rule (from the directive):** *The existence of damage does not establish coverage.* Every entry separates the **physical damage mechanism** from the **policy-defined covered cause of loss**. Coverage is adjudicated per the governing policy + jurisdiction, never assumed.

---

## 1. Loss-type taxonomy

Physical mechanisms (what happened) — each must be mapped to covered/excluded cause-of-loss analysis per form.

| # | Loss type | Typical coverage tension | Primary specialists |
|---|---|---|---|
| L01 | Fire | Direct burn vs. smoke/soot scope; arson/vacancy | Restoration, PA, Eng |
| L02 | Smoke & soot | Migration scope; "odor only" disputes | Restoration, CIH, PA |
| L03 | Water damage (accidental discharge) | Sudden/accidental vs. long-term seepage/maintenance | PA, Restoration, Plumber |
| L04 | Wind | Wind vs. wear; wind-created openings | Roofing, Eng, PA |
| L05 | Hail | Functional vs. cosmetic; repair vs. replace | Roofing, Eng, Est |
| L06 | Hurricane / named storm | Wind vs. flood allocation; % deductibles; ACC | PA, Eng, FA |
| L07 | Tornado | Wind + debris + collapse; total-loss valuation | Eng, PA, Est |
| L08 | Flood / surface water | NFIP vs. HO exclusion; wind-driven-rain line | PA, NFIP, Eng |
| L09 | Freeze / burst pipe | Freezing exclusion (vacancy/heat), ensuing water | PA, Plumber, Restoration |
| L10 | Snow & ice / ice dam | Weight-of-ice collapse vs. ice-dam water intrusion | Roofing, Eng, PA |
| L11 | Lightning | Direct strike vs. power surge; equipment proof | Eng, Electrician, PA |
| L12 | Collapse | "Abrupt" collapse definitions; hidden decay carve-backs | Eng, PA, Att |
| L13 | Structural movement | Earth-movement exclusion vs. covered cause | Eng, PA, Att |
| L14 | Earthquake / earth movement | Separate policy/endorsement; exclusion scope | Eng, PA |
| L15 | Explosion | Including vs. excluding; combustion vs. pressure | Eng, PA |
| L16 | Vehicle impact | Liability recovery overlap; owned-vehicle exclusion | PA, Est |
| L17 | Falling objects / trees | Tree-removal sublimits; "into the building" rule | PA, Est, Arborist |
| L18 | Theft | Sublimits; proof of ownership; mysterious disappearance | PA, Forensic |
| L19 | Vandalism | Vacancy exclusion; malicious-mischief scope | PA, Est |
| L20 | Civil disturbance / riot | Looting vs. vandalism; business losses | PA, FA |
| L21 | Mold / microbial | Ensuing-loss vs. mold exclusion/sublimit; cause | CIH, Restoration, Att |
| L22 | Sewer / drain backup | Backup endorsement presence; flood overlap | PA, Plumber |
| L23 | Equipment breakdown | Equipment-breakdown coverage vs. property form | Eng, FA |
| L24 | Electrical damage | Surge/arc vs. wear; code upgrades | Electrician, Eng |
| L25 | Mechanical damage | Wear exclusion vs. accidental; MEP systems | Eng, Est |
| L26 | Roof leaks | Maintenance vs. storm-created opening | Roofing, PA, Eng |
| L27 | Foundation damage | Earth-movement vs. plumbing-leak-caused | Eng, PA, Att |
| L28 | Other / potentially excluded | Case-by-case; anti-concurrent-causation | PA, Att |

---

## 2. Property-type taxonomy

### Residential
R01 single-family · R02 duplex/townhome · R03 condominium (unit) · R04 multifamily building · R05 apartment building · R06 manufactured/modular · R07 residential rental · R08 high-value custom home · R09 HOA / condo common elements

Coverage dimensions to carry on residential: dwelling/structure, other structures, ALE/loss of use, **rental income** (R07), personal property, code (O&L), reconstruction, and for R03/R09 the **condo master-vs-unit (HO-6 / "walls-in" vs. association)** split.

### Commercial
C01 office · C02 retail · C03 restaurant · C04 hotel/hospitality · C05 warehouse · C06 manufacturing/industrial · C07 medical/healthcare · C08 school/institutional · C09 mixed-use · C10 commercial condo/association · C11 multifamily investment · C12 specialized risk

Coverage dimensions to carry on commercial: building & structure, MEP systems, equipment/machinery, inventory/stock, **business interruption**, **extra expense**, **rental value**, Ordinance or Law, **tenant improvements & betterments**, debris removal, reconstruction, operational dependencies (contingent BI), specialized endorsements.

---

## 3. Knowledge-organization model (reuse, don't duplicate)

```
Loss Type → Property Type → Building System/Component → Damage/Dispute Scenario
          → Specialist Playbook → Evidence Requirements → Recovery Opportunity → Next-Best Action
```

- **Foundational playbooks** are property-agnostic (e.g., *recoverable depreciation*, *O&P*, *appraisal*, *matching*) and are **referenced** by many loss/property combinations.
- **Property-specific extensions** capture only what differs (e.g., condo master-policy interplay for R03; TI&B for commercial tenants; BI for C01–C12).
- A single real claim invokes **several** playbooks (e.g., a hurricane on a hotel → wind/flood allocation + O&L + BI + matching + debris). Cross-references live in `coverage-matrix/` and each record's `related_playbooks`.

This prevents the ~3,000–5,000-playbook planning target from becoming thousands of near-duplicates — most combinations resolve to *foundational playbook + thin property extension*, not a new full record.

---

## 4. Current coverage vs. scope

**Authored (Batch 1, v0.2, status Research Draft → Source-Verified pending review):** L05 hail, L26/O&L roof code, matching, cosmetic-only — all primarily **roofing component**, residential-weighted with commercial notes.

**Queued batches:** depreciation · O&P · ALE/loss-of-use (Batch 2) → L03 water / L02 smoke (Batch 3) → appraisal · POL/suit-limitation · BI · FEMA substantial damage (Batch 4).

**Largest un-started gaps (by rough claim frequency × financial significance):**

| Priority | Gap | Why |
|---|---|---|
| P1 | L03 water (non-weather) + L22 sewer backup | Highest residential frequency |
| P1 | L06 hurricane wind/flood allocation + BI (commercial) | Highest severity/$; CAT concentration |
| P1 | L01 fire whole-structure + contents | High severity; smoke scope disputes |
| P2 | L09 freeze/burst + L10 ice dam | Seasonal spikes; freezing-exclusion traps |
| P2 | L21 mold ensuing-loss | High dispute rate; sublimit traps |
| P2 | Condo R03/R09 master-vs-unit | Structural coverage-gap risk |
| P3 | L11 lightning / L23 equipment breakdown / L24 electrical | Proof + coverage-form overlap |
| P3 | L18 theft / L19 vandalism / L20 civil disturbance | Sublimits; proof-of-ownership |
| P3 | L07 tornado / L12 collapse / L13–L14 earth movement | Exclusion-heavy; engineer-dependent |
| P4 | L16 vehicle / L17 falling objects / L15 explosion / L25 mechanical / L27 foundation | Lower frequency or narrow |

---

## 5. Completeness rule

The knowledge bank is **not** declared complete until **every** applicable loss × property category has been *assessed* and its material competency gaps *documented* in the coverage matrix — "assessed and gap-documented" is the bar, not "a full playbook exists for every cell." Non-applicable combinations (e.g., ALE on a vacant warehouse; BI on an owner-occupied single-family home) are marked **N/A** with a one-line reason, not left blank and not padded with empty playbooks.
