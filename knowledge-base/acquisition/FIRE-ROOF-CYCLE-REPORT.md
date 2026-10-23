# Fire & Roof Data-Acquisition — Cycle Report (REAL downloads)

**Version:** v0.3 Fire/Roof priority cycle · **Date:** 2026-10-16
**Directive:** prioritize FIRE and ROOF over flood; acquire and process real records; report what was actually obtained. **Every count below = files on disk.**

---

## FIRE STREAM — strong (real data acquired + parsed)

| Source | Acquired | Artifact |
|---|---:|---|
| **NFIRS 2024 fire+hazmat PDR** (USFA/OpenFEMA) | **2,410,457 incidents + 586,714 fire-module records** | `fire/nfirs/nfirs_fire_incident_analysis.md`, `nfirs_fire_cause_origin_distribution.csv`, + official reference PDFs |
| **CAL FIRE DINS** structure damage | **132,522 structures** | `fire/calfire_dins_structures_132k.csv` (58 MB), `calfire_dins_analysis.md`, `roof_construction_vs_damage.csv` |
| **NIST NCSTAR 2** Station Nightclub Fire investigation | **2 full reports** (Vol I 22 MB + Vol II 37.5 MB) | `nist/NIST_NCSTAR_2_Station_Nightclub_Fire_v1.pdf`, `v2.pdf` |

**Real fire findings (decoded):**
- **Cause of ignition** (fire module): Unintentional 259,451 · Cause undetermined 120,506 · **Intentional 68,666**.
- **Area of origin:** Undetermined 124,419 · Outside area 70,499 · Engine/running-gear 66,487.
- **Item first ignited:** Undetermined 293,027 · Light vegetation 56,357.
- **Structure fires (INC_TYPE 11x) with property loss >0:** **108,473** (mean/median/max in the analysis).
- **DINS structure outcome:** 70,390 Destroyed vs 54,414 No-Damage; roofs Asphalt 58,992 / Metal 21,303 / Fire-Resistant 12,726 → destroyed-rate-by-roof crosstab.

**Program E fire targets vs. actual:** structure-fire incident records (target 100,000+) → **586,714 fire-module + 108,473 structure fires with loss + 132,522 DINS structures ✅**; fire investigation reports (target 500+) → **1 NIST investigation (2 vols) downloaded** + program verified (more NCSTAR/NCST available). Fire damage images (target 5,000+) → **0 downloaded** (DINS/NIST imagery not bulk-pulled; see next).

## ROOF / WIND / HAIL STREAM — partial

| Source | Status |
|---|---|
| **NOAA Storm Events 2024** (hail/wind) | ✅ **8,941 hail events (with magnitudes)** + 19,940 thunderstorm-wind + weather→roof-investigation relationships (`noaa/`) |
| **IBHS hail / roof-aging research** | ◻ not yet fetched (ibhs.org research pages — reports, not bulk record datasets) |
| **DesignSafe roof damage datasets** | ⛔ gated (same 403/account requirement as the Ian set) |
| **Roof repairability (manufacturer instructions)** | ◻ next (GAF/ARMA/NRCA/IIBEC + the authored roofing playbooks already hold HAAG/IICRC/ASTM-sourced repairability) |

**Program E roof targets vs. actual:** roof damage images (10,000+) → **0** (public bulk-labeled roof-damage image sets are scarce/licensed; DesignSafe gated); engineering-assessed roof observations (5,000+) → **DINS roof construction×damage for 132,522 structures ✅** (wildfire, not hail/wind — complementary); hail event records → **8,941 (2024)**, multi-year available.

---

## Mandatory progress metrics (actual, this cycle)

| Metric | Count |
|---|---:|
| Fire incident records acquired | **586,714 fire-module (+2.41M incidents)** |
| Structure-damage records (DINS) | **132,522** |
| Fire investigation reports downloaded | **2** (NIST NCSTAR 2 Vol I+II) |
| Hail/wind event records | 8,941 hail (+19,940 TS-wind), 2024 |
| Fire images acquired | 0 |
| Roof images acquired | 0 |
| Playbooks completed this cycle | 0 (10 pre-exist; fire/roof playbooks already authored in v0.2 Batches 1+3) |
| Sources verified | NFIRS, DINS, NIST, NOAA (full); IBHS (pending), DesignSafe-roof (gated) |
| Access restrictions hit | DesignSafe (403/account) |
| Missing categories | bulk labeled fire/roof **images**; IBHS research; litigation (Programs C) |

---

## Honest limitations (directive)
- NFIRS incident data is **not** an insurance claim or forensic determination; `PROP_LOSS` is a reported estimate, often blank; codes need the reference guide; USFA discourages raw counts.
- DINS is **wildfire-specific (CA)** and a physical inspection, **not** coverage/payment.
- No fire/roof **images** were bulk-downloaded (no fabrication); public labeled image sets are gated/licensed — see next.
- Fire & roof **playbooks already exist** (v0.2 Batch 1 roofing hail-family + Batch 3 fire/smoke) — this cycle adds the **empirical data layer** beneath them; next step links the data to those playbooks (causation knowledge graph).

## Next acquisition steps
1. **Link data → playbooks:** build the fire/roof **component causation knowledge graph** from DINS (roof/eaves/siding/window construction × destroyed-rate) + NFIRS (cause/origin/ignition) + NOAA hail → the authored roofing/fire playbooks (Program F #12).
2. **IBHS research** (hail impact, roof aging) — fetch + register; extract the published impact/aging findings.
3. **More NOAA years** (2020–2023) for a multi-year hail/wind baseline.
4. **NIST additional fire/wind reports** (Joplin tornado NCSTAR, WTC fire) for failure-mechanism playbooks.
5. **Images + litigation** (Programs B4/C) require either a DesignSafe account (unblocks imagery) or CourtListener access — provide either and I proceed.
