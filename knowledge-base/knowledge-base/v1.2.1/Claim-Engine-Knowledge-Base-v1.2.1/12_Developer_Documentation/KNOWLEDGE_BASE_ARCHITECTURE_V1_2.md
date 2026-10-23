# Knowledge Base Architecture v1.2

Eight connected intelligence layers; each retrievable alone or combined (joined on shared IDs).

| Layer | Implemented by (files) | Records |
|---|---|---|
| 1 Historical case intelligence | `01_Historical_Case_Intelligence/CLAIM_INTELLIGENCE_RECORDS.jsonl` | 359 |
| 2 Property-damage technical intelligence | `04_Damage_Mechanisms/*` | 31 mechanisms, 23 hypotheses, 59 methods |
| 3 Carrier position & denial intelligence | `02_Issue_Level_Intelligence/claim_issues.jsonl` (carrier_position) + `03` propositions | 92 documented |
| 4 Evidence & investigation intelligence | `03_Evidence_Intelligence/*` + `mechanism_evidence_requirements` | 92 propositions |
| 5 Estimate & valuation intelligence | issue scope records + playbook `estimating_considerations` | 269 scope issues |
| 6 Claim strategy intelligence | `05_Strategy_Playbooks/*` | 31 playbooks |
| 7 Legal & jurisdictional intelligence | `issue.jurisdiction` + attorney-prep VERIFY fields | 39 states (flags only) |
| 8 AI reasoning & decision-support | `06_AI_Reasoning_Prompts/*` + `07` retrieval | 9 modules |

**Storage:** line-delimited JSON (`.jsonl`) + JSON schemas. **Relationships:** id-referenced across files (case/issue/proposition/mechanism/playbook) via `issue_relationships`, `evidence_issue_relationships`, `playbook_relationships`, `knowledge_relationships`, `source_reference_index`. **Retrieval:** deterministic in-memory TF-IDF + structured filter (`07`). Each layer is independently retrievable (filter by its fields) and combinable (join on IDs).
