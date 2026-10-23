# CAL FIRE DINS — Fire Structure-Damage Dataset (real data)

**Source:** CAL FIRE Office of State Fire Marshal Damage Inspection (DINS), via CA Natural Resources Agency open-data ArcGIS. Service: `https://services1.arcgis.com/jUJYIo9tSA7EHvfZ/arcgis/rest/services/POSTFIRE_MASTER_DATA_SHARE/FeatureServer/0`; CSV: data.cnra.ca.gov item 994d3dc4569640caadbbc3198d5a3da1. **Access:** PUBLIC (open data), no auth. **Acquired:** 2026-10-16.

**Records:** 132,522 structures (within/near wildfire perimeters). **Fields:** 45 incl. construction components. **This is the fire analog to a structure-level damage dataset — destroyed/damaged outcome PLUS roof/eaves/siding/window/vent construction, year built, cause, defensive actions, assessed value, geo.**

## Artifacts
- `calfire_dins_structures_132k.csv` — full 132k-structure table
- `roof_construction_vs_damage.csv` — roof type → destroyed-rate crosstab (component intelligence)
- this report

## Damage-level distribution
| damage | count |
|---|---:|
| Destroyed (>50%) | 70,390 |
| No Damage | 54,414 |
| Affected (>0-10%) | 5,057 |
| Minor (10-25%) | 1,356 |
| Major (25-50%) | 714 |
| Inaccessible | 591 |

### Structure type (20 distinct)
| value | count |
|---|---:|
| Single Family Residence Single Story | 47,272 |
| Utility Misc Structure | 35,871 |
| Single Family Residence Multi Story | 28,386 |
| Mobile Home Double Wide | 6,262 |
| Commercial Building Single Story | 3,867 |
| Mobile Home Single Wide | 3,291 |
| Motor Home | 1,814 |
| Multi Family Residence Multi Story | 1,372 |
| Infrastructure | 942 |
| Multi Family Residence Single Story | 884 |

### Roof construction (12 distinct)
| value | count |
|---|---:|
| Asphalt | 58,992 |
| Metal | 21,303 |
| Unknown | 18,535 |
| Fire Resistant | 12,726 |
| Tile | 10,852 |
| Other | 1,488 |
| Combustible | 1,468 |
| Wood | 1,324 |
| Concrete | 1,095 |
| Concrete Slab | 7 |

### Exterior siding (10 distinct)
| value | count |
|---|---:|
| Stucco Brick Cement | 34,790 |
| Wood | 29,635 |
| Combustible | 20,937 |
| Unknown | 17,540 |
| Ignition Resistant | 9,695 |
| Fire Resistant | 6,482 |
| Metal | 5,281 |
| Other | 1,422 |
| Vinyl | 1,266 |
| Stucco/Brick/Cement | 462 |

### Top incidents (398 distinct)
| value | count |
|---|---:|
| Camp | 23,624 |
| Eaton | 18,428 |
| Palisades | 12,137 |
| Tubbs | 6,023 |
| LNU Lightning Cmplx | 5,121 |
| CZU Lightning Cmplx | 4,820 |
| Glass | 4,767 |
| Caldor | 4,444 |
| Dixie | 3,841 |
| Creek | 3,467 |

### County (52 distinct)
| value | count |
|---|---:|
| Los Angeles | 34,464 |
| Butte | 28,747 |
| Sonoma | 11,721 |
| Napa | 6,320 |
| El Dorado | 4,668 |
| Santa Cruz | 4,637 |
| Shasta | 3,790 |
| Plumas | 3,593 |
| Ventura | 3,436 |
| Lake | 3,216 |

## Component intelligence — roof construction vs. destroyed rate (structures with roof type, N>=200)
| roof construction | total | destroyed % |
|---|---:|---:|
| Asphalt | 58,992 | 59.1% |
| Unknown | 23,265 | 30.7% |
| Metal | 21,303 | 49.3% |
| Fire Resistant | 12,726 | 87.3% |
| Tile | 10,852 | 33.1% |
| Other | 1,488 | 45.4% |
| Combustible | 1,468 | 89.2% |
| Wood | 1,324 | 61.3% |
| Concrete | 1,095 | 33.5% |

## Honest limitations
- DINS covers structures **inside or within ~100 m of a fire perimeter**; not all impacted structures are captured; small margin of error.
- Construction attributes are **field-estimated by inspectors**, sometimes on destroyed structures; nulls where undetermined.
- Wildfire-specific (California); not a general fire-claims dataset and not insurance-claim data. **Destroyed/damaged outcome is a physical observation, not a coverage determination or claim payment.**
- Decode categorical fields against the **DINS data dictionary** (calfire-forestry.maps.arcgis.com item db241103701846fa8c5b945cfeedda07).