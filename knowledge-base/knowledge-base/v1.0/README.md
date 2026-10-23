# Claim Engine Knowledge Base — v1.0 (operational)

Standalone retrieval + structured-reasoning knowledge layer built from the validated 359-case corpus.
NOT model training; NOT expert-validated. Retrieval is traceable to source pages.

## Layout
- `data/` — the knowledge: CLAIM_INTELLIGENCE_SCHEMA.json, CLAIM_INTELLIGENCE_RECORDS.jsonl (359),
  CLAIM_INTELLIGENCE_RELATIONSHIPS.jsonl (359), CLAIM_STRATEGY_PLAYBOOKS.jsonl (8).
- `code/` — build_kb.py (rebuilds the knowledge from source artifacts), retrieve.py (the retrieval
  prototype; stdlib + numpy), run_demos.py (the 5 demonstrations).
- `docs/` — architecture, how-the-AI-uses-it, retrieval implementation, 5 demonstrations, CRM
  integration interface (design), knowledge-improvement process, implementation status.

## Run it
    python code/retrieve.py "evidence to challenge long-term seepage" --loss_type water_plumbing --top 5
    python code/run_demos.py docs      # regenerates the 5 demonstrations

## Honest headline
359 structured records; 57 carry a genuine attributed carrier/engineer conclusion (31 mechanism-relevant),
115 a documented outcome. The rest return loss-appropriate guidance + comparable context, clearly labeled.
Source-confirmed evidence is always separated from researcher-derived guidance. Top next step: OCR scanned
reports + human-expert validation.
