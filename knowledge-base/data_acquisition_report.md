# Claim Engine — Data Acquisition Report

**Date:** 2026-10-16 · **Rule:** every count = files actually on disk. Gated/licensed sources are reported as blockers, never fabricated.

## Acquired this program (new technical + roof sources)

| Source | Status | On disk | Reuse |
|---|---|---|---|
| DOE Common Flashing Details | ✅ downloaded | `acquisition/technical/doe_common_flashing.pdf` (1.59 MB) | US Gov public domain |
| DOE Residential Water Management | ✅ downloaded | `acquisition/technical/doe_water_management_residential.pdf` (1.63 MB) | US Gov public domain |
| NIST NCSTAR 1-3C (structural steel failure modes) | ✅ downloaded | `acquisition/technical/nist_ncstar_1-3C_steel.pdf` (37.9 MB) | US Gov public domain |
| NIST NCSTAR 1-9 (structural fire response) | ✅ downloaded | `acquisition/technical/nist_ncstar_1-9_structural_fire.pdf` (52.8 MB) | US Gov public domain |
| RoofNet v1.0 metadata | ✅ downloaded + parsed | `acquisition/roof/roofnet_metadata.csv` (49,662 records) + distribution | Metadata **CC-BY-4.0**; imagery non-commercial (not pulled) |

**RoofNet parsed distribution (49,662 real records):** MetalSheet 23,568 · Unknown 7,347 · ClayTiles 6,797 · AsphaltTiles 5,709 · AmorphousConcrete 4,112 … ; continents N.America 33,711 / Asia 7,382 / Europe 3,711; solar-panel True 629.

## Previously acquired (still on disk, verified)
FEMA NfipClaims v3 sample (100k rows), NOAA Storm Events 2024 (57,595 property events incl. 8,941 hail w/ magnitude), CAL FIRE DINS (132,522 structures), NFIRS 2024 (2.41M incidents + 586,714 fire-module), NIST NCSTAR 2 (2 vols).

## Blockers (honest — not circumvented)
- **RoofD** (6,400 labeled flat-roof defect image pairs): **no license declared** on repo + 5.7 GB on Yandex Disk → deferred; contact author for license before any use.
- **xBD / xView2** building-damage imagery: CC-BY-NC-SA-4.0 (**non-commercial**) → inappropriate for a commercial product; registered as license-restricted, not acquired.
- **DesignSafe PRJ-5700** (Hurricane Ian assessments): 403/account-gated.
- **FSRI, BSC, IBHS, NFPA**: public reports (not bulk record datasets) and/or copyrighted → next-cycle extract-and-cite, not reproduce.

**Merged registry:** `claim_engine_source_registry.csv` — **21 sources, 10 with records actually acquired.**
