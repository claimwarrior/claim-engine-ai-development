# Expected AI Behavior (developer fixtures)

Five scenarios (inputs + outputs in `developer_test_scenarios/`). These are **integration fixtures — not proof a live LLM reasoned correctly**.

| Scenario | Evidence supplied | Expected per-issue result |
|---|---|---|
| 1 Roof hail vs deterioration | insured mat-fracture + NOAA | **CHALLENGE SUPPORTABLE** (documented adverse position contradicted) |
| 2 Water long-term seepage | none | **CARRIER POSITION POTENTIALLY SUPPORTED** (carrier may be correct) |
| 3 Fire smoke contamination | chloride residue report | **CHALLENGE SUPPORTABLE** |
| 4 Structural pre-existing settlement | none | **CARRIER POSITION POTENTIALLY SUPPORTED** |
| 5 Commercial fire BI | restoration schedule + P&L | **INSUFFICIENT / investigation first** |

Also expected: an **unrelated** document → classified UNRELATED, not forced into a dispute; **conflicting** expert opinions → both preserved, no premature selection. Every historical citation must trace to a case id + page.
