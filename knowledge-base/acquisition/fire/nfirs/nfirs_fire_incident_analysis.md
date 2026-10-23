# NFIRS 2024 — Fire Incident Database (real data)

**Source:** USFA/FEMA National Fire Incident Reporting System, Public Data Release 2024 (fire+hazmat), OpenFEMA `nfirs_fire_hazmat_pdr_2024.zip`. **Access:** public domain. **Acquired:** 2026-10-16. NFIRS decommissioned Jan 2026 -> NERIS; 2025 last release.

**Records:** 2,410,457 total incidents | **586,714 fire-module records**. Relational 20-table schema; codes decoded via bundled `codelookup.txt` + NFIRS Reference Guide (copied here).

## Artifacts
- `nfirs_fire_cause_origin_distribution.csv` — decoded distributions
- `NFIRS_Complete_Reference_Guide_2015.pdf`, `Structure Fire Cause.pdf` — official references
- this report

## Incident-type mix (top; 100-series = fires)
| INC_TYPE | count |
|---|---:|
| 111 | 286,405 |
| 412 | 260,915 |
| 444 | 206,918 |
| 151 | 141,668 |
| 561 | 119,549 |
| 142 | 114,025 |
| 131 | 111,384 |
| 113 | 95,483 |
| 424 | 85,307 |
| 440 | 83,815 |
| 445 | 82,803 |
| 143 | 81,611 |

### Cause of ignition (CAUSE_IGN) — top decoded
| value | count |
|---|---:|
| Unintentional | 259,451 |
| Cause undetermined after investigation | 120,506 |
| Intentional | 68,666 |
| Cause under investigation | 59,016 |
| Failure of equipment or heat source | 58,706 |
| Act of nature | 12,865 |
| Cause, other | 7,503 |
| CAUSE OF IGNITION | 1 |

### Area of origin (AREA_ORIG) — top decoded
| value | count |
|---|---:|
| Undetermined | 124,419 |
| Outside area, other | 70,499 |
| Engine area, running gear, wheel area | 66,487 |
| Open area - outside; included are farmland, field | 46,326 |
| Cooking area, kitchen | 42,723 |
| Highway, parking lot, street: on or near | 20,517 |
| Other | 20,236 |
| Wildland, woods | 17,213 |
| Vehicle area, other | 15,202 |
| Bedroom - < 5 persons; included are jail or prison | 12,070 |

### Heat source (HEAT_SOURC) — top decoded
| value | count |
|---|---:|
| Undetermined | 296,055 |
| Heat from powered equipment, other | 35,265 |
| Arcing | 34,580 |
| Heat source: other | 31,665 |
| Radiated, conducted heat from operating equipment | 28,394 |
| Hot ember or ash | 22,996 |
| Hot or smoldering object, other | 21,029 |
| Spark, ember or flame from operating equipment | 16,147 |
| Cigarette lighter | 11,981 |
| Heat from other open flame or smoking materials | 11,696 |

### Item first ignited (FIRST_IGN) — top decoded
| value | count |
|---|---:|
| Undetermined | 293,027 |
| Light vegetation - not crop, including grass | 56,357 |
| Electrical wire, cable insulation | 24,241 |
| Rubbish, trash, or waste | 23,945 |
| Item First Ignited, Other | 21,398 |
| Cooking materials, including edible materials | 19,159 |
| Organic materials, other | 15,269 |
| Heavy vegetation - not crop, including trees | 11,963 |
| Flammable liquid/gas - in/from engine or burner | 10,373 |
| Multiple items first ignited | 9,687 |

## Structure-fire property loss (INC_TYPE 11x, loss>0)
- incidents: 108,473
- mean $78,526 · median $10,000 · max $274,427,300

## Honest limitations
- Fire-department incident data is NOT an insurance claim or forensic determination. Cause/origin = responding dept's coded assessment.
- `PROP_LOSS` is a reported estimate (often blank/zero); not a claim payment.
- Raw NFIRS as a simple count of fires/deaths/loss is explicitly discouraged by USFA; codes need the reference guide.