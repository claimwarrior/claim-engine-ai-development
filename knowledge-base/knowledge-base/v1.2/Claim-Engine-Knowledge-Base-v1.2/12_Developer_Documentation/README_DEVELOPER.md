# Claim Engine Knowledge Base v1.2 — Developer Package (START HERE)

This is an **intelligence + integration package**, not an application. It gives your CRM's existing AI the knowledge, schemas, retrieval code, and reasoning instructions to analyze property-damage claims. You wire it to your own LLM and CRM.

## What the package contains
| Folder | Contents |
|---|---|
| 01_Historical_Case_Intelligence | 359 case records + schema |
| 02_Issue_Level_Intelligence | 308 issue records + evidence/issue links + recommendations |
| 03_Evidence_Intelligence | 92 evidence propositions + issue relationships + source refs + schema |
| 04_Damage_Mechanisms | 31 mechanisms, 23 competing-hypothesis sets, 59 investigation methods, evidence requirements |
| 05_Strategy_Playbooks | 31 conditional playbooks (v1.2) + conditions + evidence reqs + relationships |
| 06_AI_Reasoning_Prompts | 9 provider-neutral reasoning modules (system prompt + I/O schemas + examples) + workflows |
| 07_Knowledge_Retrieval | deterministic retrieval code + metadata schema + config |
| 08_CRM_Integration_Schemas | CRM input / analysis output / retrieval request+response schemas |
| 09_Developer_Test_Scenarios | 5 scenarios (input+output) + expected behavior + acceptance tests |
| 10_Knowledge_Ingestion | ingestion/promotion/versioning code + version manifest |
| 11_Source_References | 308-row source-reference index (record → document → page) |
| 12_Developer_Documentation | this README, checklist, data dictionary, coverage, responsibilities, architecture |

## What is already implemented (by Claude)
Structured knowledge, evidence relationships, technical/mechanism intelligence, conditional playbooks, the 9 reasoning-module instructions, deterministic retrieval code, all integration schemas, and 5 developer fixtures.

## What you (the CRM developer) must implement
LLM API wiring (modules in 06), live claim-document access, OCR/vision where needed, production retrieval infra, CRM workflow, auth, tenant isolation, security, monitoring, human-review UI, and production evaluation. See `CLAUDE_VS_DEVELOPER_RESPONSIBILITIES.md`.

## How to import the knowledge
All data is line-delimited JSON (`.jsonl`) + JSON schemas — load directly. No DB required. Keep the four source categories separate: `[ACTIVE]`, `[HISTORICAL KB]`, `[GENERAL]` technical guidance, `[AI]` analysis.

## How to connect it to your AI
1. Load the knowledge (01–05) and build the retrieval index (`07_Knowledge_Retrieval/knowledge_retrieval_package/hybrid_retrieval.py` — pure Python + numpy, TF-IDF, deterministic).
2. For each claim, run the 9 modules in `06_AI_Reasoning_Prompts` against your LLM, feeding retrieved records as context (RAG — not fine-tuning).
3. Return results per `08_CRM_Integration_Schemas/copilot_analysis_output_schema.json`.

## How to run retrieval
`python knowledge_retrieval_package/hybrid_retrieval.py "hail vs wear and tear" --mechanism roof_wind_hail --require_documented_carrier`

## How to interpret citations
Every historical assertion carries `{case_id, source_document, page, statement_type}` and a `verification_status`. Treat `SOURCE_EXTRACTED`/`AI_DERIVED` as unverified until expert review. Historical knowledge **never** establishes facts about the active claim.

## How to validate the integration
Run the 5 scenarios in 09 and check against `INTEGRATION_ACCEPTANCE_TESTS.md` (includes carrier-may-be-correct, insufficient-evidence, supportable-challenge, unrelated-document, and conflicting-expert cases).

## Honest status
No LLM reasoning here has been validated on a live model — that is your integration+test step (execution rule 10). Record counts are actual; nothing is inflated.
