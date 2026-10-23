# AI Reasoning Integration Guide

Nine modules in `ai_reasoning_prompts/MODULE_1..9.md`, each with a provider-neutral system prompt, task template, input + output JSON schema (in `ai_module_input_schemas/` and `ai_module_output_schemas/`), decision rules/safeguards, citation requirements, example I/O, and limitations.

**Run order** (`ai_reasoning_workflows.json`):
1 issue identification → 2 carrier-position analysis → 3 evidence analysis → 4 competing causation → 5 historical knowledge application → 6 investigation → 7 AI-vs-carrier → 8 strategy → 9 attorney prep.

**Integration pattern:** feed each module's input + retrieved `[HISTORICAL KB]` records to YOUR LLM; parse the JSON; chain to the next module. This is RAG (retrieval in context), **not** fine-tuning. Keep the four source categories separate; require a citation on every historical statement; never default to challenging the carrier. The prompts assume no specific provider.
