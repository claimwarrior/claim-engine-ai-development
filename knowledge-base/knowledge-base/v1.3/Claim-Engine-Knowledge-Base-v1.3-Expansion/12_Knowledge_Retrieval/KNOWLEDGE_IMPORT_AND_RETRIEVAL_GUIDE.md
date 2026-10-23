# Knowledge Import & Retrieval Guide

## Import
Load the `.jsonl` files directly (one JSON object per line). No database required. Schemas in `01`/`03`/`08` define every field.

## Retrieval
`knowledge_retrieval_package/hybrid_retrieval.py` (pure Python + numpy) builds a TF-IDF index at import and supports: keyword, TF-IDF semantic, structured filters (loss_type, damage_mechanism, documented-carrier, building_component, estimate scope, investigation method, evidence gap, property_type, jurisdiction, legal issue, playbook), and an 8-factor evidence ranker. Results expose matched filters, relevance, rank_score, source documents, and verification status (so the developer can see *which* records matched, *why*, and whether they are verified).

## Reproducible index build
Deterministic; nothing to persist. To add records, append to the `.jsonl` and re-import.

## Optional embeddings
Not required for initial integration. If desired, precompute sentence embeddings over each record's text view, store `{id, vector}`, and swap cosine-over-embeddings behind the same `search()` signature (see `retrieval_configuration.json`).
