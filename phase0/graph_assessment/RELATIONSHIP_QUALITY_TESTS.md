# Relationship-Quality Test Spec (Phase 0, item 0-5) — gates graph activation (Phase 1-1)

Defines the acceptance tests any graph edge must pass before it is published. Grounded in the measured
`graph_data_coverage.json`. Only the 3 POPULATABLE edge types are in scope for Phase 1; blocked edges
wait for their data precondition.

## Edge types & activation status
| Edge type | Data verdict | Phase-1 action |
|---|---|---|
| `CASE —disputes→ CARRIER_POSITION` | POPULATABLE | build + test |
| `CASE —cites→ POLICY_PROVISION` | POPULATABLE | build + test |
| `FINDING —resolves→ ISSUE` | POPULATABLE | build + test |
| `ISSUE —resulted_in→ OUTCOME` | SPARSE | build only where both present; flag coverage |
| `CASE —involves→ CARRIER (party)` | BLOCKED (empty case names) | **defer** until bounded case-name enrichment |
| `ENGINEER_OPINION —contradicts→ ENGINEER_OPINION` | BLOCKED (0% competing) | **defer** until Phase-1 value-based acquisition raises adversarial coverage |
| `CASE —related_to→ CASE` | code exists | enrich names first, then test |

## Quality tests (numeric acceptance targets)
1. **Edge precision ≥ 0.90** on a sampled set: a human-checkable claim ("this edge asserts X") is correct. Measured on a ≥30-edge sample per edge type (SME-spot-checked).
2. **Duplicate-link false-positive rate ≤ 0.05** for `related_to`/`DUPLICATE_DOCKET` (no two unrelated cases linked). Current name-similarity threshold 0.86 must be validated against this.
3. **Type-correctness = 1.0** on honesty-critical edges: a `CONTRADICTS` edge genuinely contradicts (not merely opposing parties); a `resolves` edge is a real court finding, not an allegation. Cross-checked against the SME gold set.
4. **Provenance completeness = 1.0**: every edge carries `source_proposition`/`source` + `verification_status` (AI_DERIVED/PROVISIONAL unless corroborated). Must not regress the existing 100% pinpoint-source metric.
5. **No orphan references**: every edge endpoint resolves to an existing node id (reuse `validate_v121`-style checks).

## Backward-compat / migration / regression
- **Backward-compatible:** additive edge files + an index; existing records unchanged.
- **Migration:** additive only; a one-time bounded case-name enrichment pass (API-gated) for the deferred party/related edges.
- **Regression detection:** these 5 tests re-run on every graph rebuild; an edge type that fails its target is not published.
