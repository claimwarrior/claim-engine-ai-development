# How Claim Engine's AI Uses This Knowledge

Precise, honest answers. **The language model is not being trained or fine-tuned.** Claim Engine becomes knowledgeable by *retrieving* structured, source-cited knowledge at question time and *reasoning* over it — "retrieval + structured reasoning," not "learning" in the weights sense.

## The 10 questions, answered
| # | Question | Answer |
|---|---|---|
| 1 | Are we training or fine-tuning a model? | **No.** No weights are updated. Nothing is "trained." |
| 2 | Are we building a RAG knowledge base? | **Yes** — this is retrieval-augmented generation: a retriever selects source-cited records, which are placed in the model's context at answer time. |
| 3 | Are we using vector embeddings? | **Not yet.** The prototype uses **TF-IDF** (term-weighted lexical vectors) + structured filters. Embeddings are a planned optional upgrade; not required to function. |
| 4 | Structured JSONL intelligence records? | **Yes** — `CLAIM_INTELLIGENCE_RECORDS.jsonl` (359), the primary knowledge store. |
| 5 | Relational DB or knowledge graph? | **No** — file-based JSONL + an in-memory index. A graph/DB is planned only if scale requires it. |
| 6 | Case-based reasoning? | **Yes** — retrieval returns the most similar historical cases + their attributed conclusions and outcomes; reasoning is by analogy to those cases. |
| 7 | Generating claim-strategy playbooks? | **Yes** — 8 denial→action playbooks, now linked to supporting case IDs. |
| 8 | Separate evaluation dataset? | **Yes** — the 20-case unseen holdout (kept apart from the knowledge build) + the competency scenarios. |
| 9 | Which components are implemented? | Structured records, relationships, playbooks, the TF-IDF+filter retriever, the 5 demonstrations, the eval set. |
| 10 | Which are planned, not implemented? | Vector embeddings, knowledge graph/DB, live CRM wiring, human-expert validation, OCR of scanned reports. |

## How a NEW claim is analyzed without retraining
1. The Copilot receives the active claim (loss type, denial letter, inspection findings, photos, estimate, jurisdiction, stage).
2. It forms a **query + structured filters** (e.g. loss_type=water_plumbing, ground=excluded_cause).
3. `retrieve.py` returns the top source-cited intelligence records and comparable cases, ranked by relevance × evidence-quality.
4. The model composes an analysis **grounded in those retrieved records**, keeping SOURCE-CONFIRMED evidence separate from RESEARCHER-DERIVED guidance, and emits a 3-tier recommendation + attorney-prep checklist.
5. Nothing about the model changes; the "knowledge" lives in the retrievable records, which can be edited/extended without touching the model.

## Would fine-tuning help at this stage?
**No measurable advantage now, and material risk.** Reasons:
- The genuine, source-confirmed base is small (**57 attributed carrier conclusions; 31 mechanism-relevant**). Fine-tuning on that volume would overfit and, worse, **bake in any extraction errors** as if they were facts — the opposite of what the audits fought to remove.
- Retrieval keeps every claim **traceable to a source page** (critical for insurance/legal defensibility); fine-tuning dissolves that traceability into weights.
- Corrections are instant with retrieval (edit a record); with fine-tuning they require re-training.
- **Recommendation:** stay with retrieval + structured reasoning. Revisit fine-tuning only after (a) OCR + expert validation produce a few thousand validated, source-confirmed records, and (b) an eval shows retrieval genuinely plateauing.
