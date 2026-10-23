# Copilot Integration Guide (v1.1)

The Copilot API is a library contract (`code/copilot_api.py`), not a server. A deployment wraps `dispatch(request)` behind auth + per-claim authorization.

## Operations (JSON in / JSON out)
- `analyze_claim` — full 10-section grounded analysis of an active claim.
- `analyze_issue` — one issue + competing hypotheses + strategy.
- `retrieve_relevant_cases` — issue-level historical cases with citations.
- `retrieve_strategy_playbooks` — playbooks for a mechanism.
- `identify_evidence_gaps` / `generate_investigation_recommendations` — what to collect/verify.
- `generate_attorney_referral_prep` — legal questions (VERIFY) + evidence checklist.
- `explain_sources` — trace every historical assertion to case id + document + statement type.

## Request example
```json
{ "operation": "analyze_claim", "active_claim": { "loss_type": "roof_wind_hail", "state": "TX", "carrier_position": "wear and tear not hail", "available_evidence": ["mat fracture test squares", "NOAA 1.75in"] } }
```
## Separation & isolation (mandatory)
- Every response labels `[ACTIVE]` (caller claim) vs `[HISTORICAL KB]` (public, de-identified, cited).
- Historical knowledge NEVER establishes facts about the active claim.
- `tenant_isolation` is declared on every response; cross-customer active data is never used without authorization. Auth/isolation enforcement is the deploying systems responsibility (not built in this phase).
## LLM
- `llm_adapter.py` auto-detects Anthropic/OpenAI creds + SDK; absent both, a deterministic fallback runs and `actual_LLM_invoked=false` is reported. Grounding to sources holds in both modes.
