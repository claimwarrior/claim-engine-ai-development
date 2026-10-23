# Wave 1 — Data Acquisition Report (REAL downloads, honest counts)

**Version:** v0.3 Data-Acquisition Wave 1 · **Date:** 2026-10-16
**Directive:** "Do not respond with only a plan. Begin execution… Never report planned targets as completed acquisitions. If no real records were downloaded, explicitly report zero."
**This report describes data that was actually downloaded and parsed to files on disk.**

---

## Part 22 — mandatory progress metrics (actual)

| Metric | Actual count | Evidence |
|---|---:|---|
| Sources discovered | 7 | `source-registry.csv` |
| Sources verified (access confirmed) | 3 full + 2 metadata | FEMA v3, NOAA, OpenFEMA catalog (full); DesignSafe, NIST (metadata) |
| Files downloaded | 13 | 10 FEMA pages + NOAA .gz + NOAA .csv + catalog |
| Files successfully parsed | 12 | 10 FEMA pages → 1 CSV; NOAA CSV → subset |
| **FEMA claim records acquired** | **100,000** | `fema/fema_nfip_claims_sample_100k.csv` (43 MB, 84 fields) |
| **NOAA event records acquired** | **69,801** (57,595 property-relevant) | `noaa/noaa_storm_events_2024_property.csv` |
| Engineering-assessed buildings acquired | **0** | DesignSafe PRJ-5700 download **blocked (403/auth)** |
| Damage images acquired | 0 | (DesignSafe/NIST imagery gated / not yet fetched) |
| Technical investigations processed | 0 | NIST metadata verified; reports not yet downloaded |
| Litigation cases acquired | 0 | CourtListener = Wave 3 |
| Complete authorized claims acquired | 0 | requires rights-holder authorization (Part 13) |
| Specialist playbooks completed (this wave) | 0 | 10 pre-exist from v0.2 |
| Expert-reviewed records | 0 | none fabricated |
| Synthetic cases created | 0 | Wave 5 |
| Evaluation cases completed | 0 | Wave 5 |
| **Failed downloads / access restrictions** | 2 | DesignSafe PRJ-5700 (HTTP 403), NIST reports (not yet attempted) |

---

## What was actually acquired

### 1. FEMA NFIP claims — ✅ 100,000 real records
- **Endpoint resolved:** the documented `v2/FimaNfipClaims` is **deprecated and frozen (2026-06-01, empty data array)**; via the OpenFEMA DataSets catalog I resolved the live replacement: **`https://www.fema.gov/api/open/v3/NfipClaims`** (entity `NfipClaims`, v3).
- **Total available:** 2,725,989. **Acquired:** first **100,000** by `id` (10 pages × 10,000), 237 MB raw JSON → normalized to a **43 MB, 84-field CSV**.
- **Artifacts:** `fema/fema_nfip_claims_sample_100k.csv`, `fema/field_dictionary.csv`, `fema/fema_nfip_analysis.md`.
- **Real findings (sample):** top states **LA (17,865), FL (16,437), TX (14,497)**, NJ, NY, NC; **73,895/100,000 (73.9%)** had a building-claim payment >0; mean building payment (of paid) ≈ **$36,350**.
- **Discipline:** a paid amount does **not** establish full technical damage scope or full amount owed; coded fields preserved (decode via official FEMA data dictionary); sample is first-100k, not nationally representative.

### 2. NOAA Storm Events 2024 — ✅ 69,801 real events
- **Source:** `StormEvents_details-ftp_v1.0_d2024_c20260728.csv.gz` (NCEI bulk). Downloaded (12.7 MB gz → 70 MB CSV), parsed.
- **Artifacts:** `noaa/noaa_storm_events_2024_property.csv` (57,595 property-relevant), `noaa/weather_to_property_relationships.csv`, `noaa/noaa_analysis.md`.
- **Real findings:** Thunderstorm Wind 19,940 · **Hail 8,941 (all with magnitude; N ≥1.0″ computed)** · Flash Flood 4,661 · High Wind 3,994 · Heavy Snow 2,210.
- **Discipline:** built an **evidence hierarchy** (weather occurrence → probable exposure → property-specific observation → verified causation). Weather proximity never proves site-specific damage.

### 3. DesignSafe Hurricane Ian (Fort Myers Beach) — ⛔ metadata-verified, download blocked
- **Confirmed:** DesignSafe **PRJ-5700**, "Virtual Damage Assessment and First-floor Elevation Estimation: Fort Myers Beach, Hurricane Ian (2022)" (Amini, Cox, Barbosa, Appleton-Figueira, 2024) — **3,408 assessed buildings**, 0–6 damage scale, pre/post street + aerial imagery, component-level damage + first-floor elevation. (91 downloads, won a 2025 DesignSafe Dataset Award.)
- **Blocker:** `HTTP 403` to automated fetch; DesignSafe Data Depot requires an **account + data-use agreement**.
- **Runnable acquisition method:** register a DesignSafe account → open PRJ-5700 in the Data Depot → download, **or** use the Tapis/Agave API with an authenticated token (`designsafe-ci.org` developer API). Confirm the dataset's license on download before ingesting imagery.

### 4. NIST Disaster & Failure Studies — ⛔ metadata-verified, not yet downloaded
- **Confirmed program + investigations:** completed NCST Act investigations — **WTC (NCSTAR series), Station nightclub fire, Joplin tornado**; ongoing — **Hurricane Maria, Champlain Towers South (Surfside)**. Reports are public PDFs on nist.gov.
- **Next:** download specific NCSTAR/NCST report PDFs (public domain) and extract failure-mechanism investigation playbooks (Part 5).

---

## Coverage dashboard (Deliverable M — Wave 1 slice)
| Data domain | Target | Acquired | Status |
|---|---:|---:|---|
| FEMA NFIP claims | 100,000+ | 100,000 | ✅ sample acquired (of 2.73M) |
| NOAA weather events | — | 69,801 | ✅ 2024 acquired (more years available) |
| Engineering-assessed buildings | 5,000+ | 0 | ⛔ DesignSafe gated (method provided) |
| Technical investigations | 500+ | 0 | ◻ NIST metadata only (next) |
| Litigation cases | 5,000+ | 0 | ◻ Wave 3 (CourtListener) |
| Verified authoritative sources | 1,000+ | ~150 held + 7 this wave | ◻ ongoing |

## Honesty statement (directive §23)
Every count above reflects **files that exist on disk**. No downloads, records, images, expert reviews, or sources were fabricated. Blocked sources are reported as blocked with the exact HTTP status and a runnable acquisition path. A paid claim amount is not a damage scope; a weather event is not site damage; coded fields are decoded only via official dictionaries.

## Next (Wave 1 continuation → Wave 2)
1. **NIST reports** — download specific NCSTAR/NCST PDFs; extract failure-mechanism playbooks.
2. **NOAA** — add more years (2020–2023) for a multi-year hail/wind baseline.
3. **DesignSafe** — provide the account/API path to the user to unblock PRJ-5700 (3,408-building component-level damage — high value for the component knowledge graph).
4. **Wave 2** — technical source registry (ICC/NFPA/IICRC/ASTM/ASCE metadata + access status) and first evidence-linked component knowledge-graph entries from NOAA/FEMA.
