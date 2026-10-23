# FEMA NFIP Claims — Acquisition & Analysis (real data)

**Source:** OpenFEMA API `https://www.fema.gov/api/open/v3/NfipClaims` (NfipClaims v3; the v2 `FimaNfipClaims` endpoint is deprecated/frozen 2026-06-01).
**Acquired:** 100,000 real records (sample; first 100k by `id`). **Total available:** 2,725,989. **Fields:** 84. **Access:** public, no auth, OpenFEMA terms (U.S. Government public domain, redacted). **Acquired date:** 2026-10-16.

## Artifacts produced
- `fema_nfip_claims_sample_100k.csv` — normalized 100k-record table (all 84 fields)
- `field_dictionary.csv` — per-field population %, type, example
- this analysis report

## Data-quality

- Unique `id`: True (100,000 distinct)
- Year-of-loss range: 1978–2026
- Building-claim paid (>0): 73,895 of 100,000 (73.9%)

### By state (56 distinct)
| value | count |
|---|---:|
| LA | 17,865 |
| FL | 16,437 |
| TX | 14,497 |
| NJ | 7,484 |
| NY | 6,498 |
| NC | 4,101 |
| PA | 2,875 |
| MS | 2,435 |
| CA | 1,970 |
| IL | 1,926 |
| VA | 1,903 |
| MO | 1,827 |

### Cause of damage (code — decode via FEMA data dictionary) (13 distinct)
| value | count |
|---|---:|
| 4 | 44,245 |
| 1 | 25,260 |
| 2 | 20,146 |
| 0 | 7,674 |
| B | 550 |
| 3 | 487 |
| D | 180 |
| 9 | 62 |
| A | 27 |
| 7 | 25 |
| C | 16 |
| 8 | 13 |

### Occupancy type (code) (14 distinct)
| value | count |
|---|---:|
| 1 | 65,399 |
| 11 | 15,374 |
| 4 | 6,366 |
| 2 | 4,870 |
| 3 | 2,964 |
| 18 | 1,426 |
| 15 | 904 |
| 6 | 895 |
| 12 | 741 |
| 16 | 368 |
| 14 | 346 |
| 13 | 307 |

### Flood zone (current) (48 distinct)
| value | count |
|---|---:|
| AE | 17,886 |
| X | 6,145 |
| A | 1,035 |
| VE | 1,016 |
| C | 339 |
| B | 320 |
| AHB | 285 |
| AH | 221 |
| AO | 162 |
| A08 | 159 |
| A10 | 115 |
| A07 | 99 |

### Payment statistics (building claim)

- count with building payment >0: 73,895
- mean paid (of paid): $36,350
- median paid (of paid): $12,141
- max paid: $3,834,214

## Honest limitations
- This is a **100k sample of 2.73M** (first-by-id), not the full dataset and not a random/stratified sample — distributions are indicative, not nationally representative.
- Coded fields (causeOfDamage, occupancyType, etc.) require the **official FEMA NFIP data dictionary** to decode; codes are preserved, not guessed.
- **A paid amount does NOT establish the full technical scope of damage, nor the full amount contractually owed** (directive §3).
- Redacted/aggregated by FEMA for privacy; geographic precision limited.