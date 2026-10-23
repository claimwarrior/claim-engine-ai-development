# Implementation Boundaries

## Completed by Claude (in this package)
- Structured knowledge (359 cases, 308 issues, 92 evidence propositions).
- Evidence relationships + classifications tied to propositions.
- Technical/mechanism intelligence (31 mechanisms, 23 hypothesis sets, 59 methods).
- 31 conditional strategy playbooks.
- 9 provider-neutral AI reasoning-module instructions + I/O schemas.
- Deterministic retrieval components (TF-IDF + structured filter + evidence ranker).
- CRM integration schemas (input / output / retrieval request+response).
- 5 developer test fixtures + acceptance tests.
- Knowledge-ingestion/versioning code + provenance states.

## To be completed by the CRM developer
- LLM API integration (wire the 9 modules to your provider).
- Live claim-document access; OCR / vision where required.
- Production retrieval infrastructure (optional embeddings).
- CRM workflow integration; user permissions; **tenant isolation**; security; monitoring.
- Human review interfaces for the EXPERT_APPROVED gate.
- Production evaluation and deployment.

Rule: this package does not deploy an LLM, require credentials, or build the CRM. No AI reasoning is claimed validated until you integrate and test a live model.
