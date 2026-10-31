# Canonical Statement-Type Vocabulary (Phase 0, items 0-1 & 0-3)

**Canonical source of truth:** `pipeline/classify13.py` (`SUBSTANTIVE` set). v1.3 (read-first) is the canonical lineage; v1.2.1 (classify11) is frozen-legacy.

## Canonical labels (14)
`CARRIER_STATEMENT`, `COURT_REPORTED_CARRIER_POSITION`, `CARRIER_ENGINEER_OPINION`, `INDEPENDENT_ENGINEER_OPINION`, `ENGINEER_OPINION_UNSPECIFIED`, `POLICYHOLDER_ALLEGATION`, `EXPERT_OPINION`, `INSPECTION_OBSERVATION`, `ESTIMATE_FINDING`, `POLICY_LANGUAGE`, `COURT_FINDING`, `COURT_PROCEDURAL_RULING`, `DOCUMENTED_OUTCOME`, `OTHER_SUBSTANTIVE_SOURCE_FACT`.

## Legacy → canonical alias map (backward-compatible; NO data migration required)
| Legacy label (v1.2.1 / classify11-12) | Canonical (v1.3) | Why |
|---|---|---|
| `OTHER_SOURCE_FACT` | `OTHER_SUBSTANTIVE_SOURCE_FACT` | renamed for clarity |
| `ENGINEER_OPINION` | `ENGINEER_OPINION_UNSPECIFIED` | v1.3 split engineer by retaining party; the un-split legacy label = party unknown |

Readers accept legacy labels via this alias; writers emit only canonical labels. The validator `validate_labels.py` enforces this (exit 1 on any non-canonical, non-aliased label). **Verified:** v1.3 props pass directly; v1.2.1 props pass via alias (both exit 0).

## Backward-compatibility / migration / regression
- **Backward-compatible:** yes — legacy data reads unchanged through the alias; no existing file is rewritten.
- **Data migration:** none required. (A future optional relabel of legacy files would be a separate, approved, append-only migration.)
- **Regression detection:** `validate_labels.py` run on any shipped propositions file; add to the release checklist.
