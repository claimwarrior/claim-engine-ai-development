# NOAA Storm Events 2024 — Acquisition & Analysis (real data)

**Source:** NOAA NCEI Storm Events Database bulk file `StormEvents_details-ftp_v1.0_d2024_c20260728.csv.gz` (https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/). **Access:** public domain (U.S. Government). **Acquired:** 2026-10-16.

**Events in 2024 file:** 69,801 | **Property-relevant subset written:** 57,595 | **Columns:** 51

## Artifacts
- `noaa_storm_events_2024_property.csv` — property-relevant events (hail/wind/tornado/flood/freeze/lightning/snow)
- `weather_to_property_relationships.csv` — event→investigation-pathway + evidence hierarchy
- this report

## Event-type distribution (top)
| event | count |
|---|---:|
| Thunderstorm Wind | 19,940 |
| Hail | 8,941 |
| Flash Flood | 4,661 |
| High Wind | 3,994 |
| Winter Weather | 3,557 |
| Drought | 3,473 |
| Heat | 3,171 |
| Excessive Heat | 2,660 |
| Flood | 2,472 |
| Heavy Snow | 2,210 |
| Marine Thunderstorm Wind | 2,192 |
| Tornado | 2,137 |
| Winter Storm | 2,112 |
| Strong Wind | 1,311 |
| Heavy Rain | 918 |

## Hail magnitude (inches), 2024
- hail events with magnitude: 8,941
- median: 1.0 in · max: 7.02 in · ≥1.0in (functional-damage threshold per roofing research): 7,421

## Evidence-hierarchy discipline (directive §6)
**Weather-event proximity does NOT prove a specific property was damaged.** Hierarchy: (1) weather occurrence → (2) probable exposure → (3) property-specific observation → (4) verified causation. Never infer site-specific damage from an event record alone.