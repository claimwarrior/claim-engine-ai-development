# Current Knowledge Base Architecture

*Factual inspection of the actual files on disk (counts verified, not assumed). Implemented components are separated from planned ones.*

## Implemented components (exist, with real record counts)
| File | Records | Type | Accessible to AI? | Used or stored? |
|---|---:|---|---|---|
| `v0.6-audit/AUTHORITATIVE_CASE_MANIFEST.csv` | 359 | the authoritative case list (metadata index) | yes (CSV) | used (source of truth) |
| `auto-extracted/case_intelligence_records.jsonl` | 359 | **structured knowledge** per case (loss type, grounds, carrier position, investigation, scope, recommendation tier) | yes | **now used** by the KB builder + retrieval |
| `auto-extracted/case_reasoning_records_auto.jsonl` | 359 | attributed statements (carrier-conclusion vs policy/allegation/deposition) + source file+page | yes | used (supplies the genuine conclusions) |
| `v0.5.../denial_to_action_framework.jsonl` | 8 | **strategy intelligence** (denial→action playbooks) | yes | used (now enriched with case IDs) |
| `auto-extracted/case_outcomes.jsonl` | 453 | documented dispositions + nature_of_suit | yes | used (115 map to documented outcomes in-set) |
| `auto-extracted/case_scope_terms.jsonl` | 359 | estimate line-item language | yes | used (estimate intelligence) |
| `auto-extracted/damage_image_labels.jsonl` | 22,477 | **raw evidence index** (photo tags by case/page) | yes | partially used (profiles) |
| `auto-extracted/damage_to_scope_map.jsonl` | 156 | aggregate damage→scope map | yes | available |
| `auto-extracted/expert_narrative_records.jsonl` | 19 | bespoke human-synthesized strategy | yes | used (lessons) |
| `scratchpad/attribution.py`, `cl_intelligence_v3.py`, `cl_synthesize_v3.py` | — | extraction/attribution/synthesis **code** | n/a | active pipeline |

## NEW in this build (the operational knowledge layer)
| File | Records | Type |
|---|---:|---|
| `knowledge-base/v1.0/data/CLAIM_INTELLIGENCE_SCHEMA.json` | — | schema (the record contract) |
| `knowledge-base/v1.0/data/CLAIM_INTELLIGENCE_RECORDS.jsonl` | 359 | **reusable intelligence** (dimensions A–F + 6 separated knowledge categories + required fields) |
| `knowledge-base/v1.0/data/CLAIM_INTELLIGENCE_RELATIONSHIPS.jsonl` | 359 | the problem→causes→evidence→investigation→cases→strategy→attorney chain |
| `knowledge-base/v1.0/data/CLAIM_STRATEGY_PLAYBOOKS.jsonl` | 8 | playbooks enriched with supporting case-intelligence IDs |
| `knowledge-base/v1.0/code/retrieve.py` | — | **functional retrieval prototype** (structured filter + TF-IDF) |

## Architecture diagram (implemented vs planned)
```
 SOURCE EVIDENCE (raw, preserved)                IMPLEMENTED (this build)                 PLANNED (not built)
 ┌───────────────────────────────┐   ┌──────────────────────────────────────┐   ┌──────────────────────────┐
 │ 359 case folders (PDF exhibits)│   │ CLAIM_INTELLIGENCE_RECORDS.jsonl (359)│   │ vector embeddings store  │
 │ 22,477 photo labels            │──▶│ CLAIM_INTELLIGENCE_RELATIONSHIPS (359)│   │ knowledge graph DB       │
 │ 453 outcomes                   │   │ CLAIM_STRATEGY_PLAYBOOKS.jsonl (8)     │   │ human-expert validation  │
 │ attribution.py / v3 pipeline   │   │ retrieve.py  (TF-IDF + structured)    │──▶│ CRM Copilot live wiring  │
 └───────────────────────────────┘   │ 5 demonstrations (run on real data)   │   │ OCR of scanned reports   │
                                      └──────────────────────────────────────┘   └──────────────────────────┘
```

## Honest state of each
- **Raw evidence:** present and preserved (not touched).
- **Structured knowledge:** built (359 records); of these **57 carry a genuine attributed carrier conclusion**, 115 a documented outcome; the rest are template/retrieval context with grounds signals clearly marked unverified.
- **Strategy intelligence:** 8 playbooks, now linked to the cases that exhibit each denial ground.
- **Retrieval index:** implemented locally (TF-IDF + structured filters); **no vector DB, no paid service** — by design at this stage.
- **Not implemented:** vector embeddings, knowledge graph DB, live CRM integration, human-expert validation, OCR of scanned reports.

## What additional processing is needed (per component)
- scanned-report cases → OCR to recover carrier conclusions (raises the 57 genuine materially).
- image labels → human validation before any model-training use.
- playbooks → non-roof (fire/water/structural) authored playbooks.
- jurisdiction → per-state legal research to replace the VERIFY flags.
