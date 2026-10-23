# CRM Developer Integration Guide

## Contract
- **CRM → AI:** `crm_input_schema.json` — no field is required; the AI must handle incomplete claims.
- **AI → CRM:** `copilot_analysis_output_schema.json` — 13 sections; four source categories kept separate; recommendation enum; citations required.
- **AI → KB:** `knowledge_retrieval_request_schema.json` / `knowledge_retrieval_response_schema.json`.

## Rules
- Distinguish `[ACTIVE]` active-claim evidence, `[HISTORICAL KB]` case knowledge, `[GENERAL]` technical guidance, `[AI]` analysis — never one undifferentiated category.
- Historical knowledge never establishes active-claim facts.
- Stable IDs (CE-INTEL / CE-ISSUE / CE-PROP / DM / PB); `schema_version` on every schema.
- The AI must be able to conclude the carrier may be correct.

## Versioning
All schemas carry `schema_version: 1.2`. Additive fields are backward-compatible; breaking changes bump the minor version.
