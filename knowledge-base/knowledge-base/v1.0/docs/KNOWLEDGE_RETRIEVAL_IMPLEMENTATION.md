# Knowledge Retrieval Implementation

## Technology selected (and why)
- **Local, stdlib + numpy only. No paid services, no external DB, no vector store.** Chosen because the corpus is small (359 records), traceability matters more than scale, and the project explicitly wants "the simplest appropriate architecture" without unnecessary infrastructure.
- **TF-IDF lexical ranking** (pure Python, built in `retrieve.py`) gives semantic-ish relevance without an embeddings dependency. If sentence embeddings become available later, the same `search()` interface can swap in cosine-over-embeddings — the record schema does not change.
- **Structured metadata filtering** runs first (loss_type, denial_ground, material, property_type, state, min_quality, require_genuine_conclusion), then TF-IDF ranks within the filtered set, then an **evidence-quality boost** reorders toward source-confirmed records.

## What it supports (all implemented)
- Structured metadata filtering ✓
- Full-text + TF-IDF semantic ranking ✓
- Source citations (file + page) on every result ✓
- Evidence-quality ranking (0–7 score) ✓
- Jurisdiction filtering (`--state`) ✓
- Case similarity / related-strategy discovery (`related_intelligence_ids`) ✓
- SOURCE-CONFIRMED evidence separated from RESEARCHER-DERIVED guidance in every result ✓

## How to run
```
python knowledge-base/v1.0/code/retrieve.py "QUERY" [--loss_type X] [--ground Y] [--material Z] [--state ST] [--min_quality N] [--require_genuine] [--top K]
```
Example answers the KB can produce (run against real data):
- "evidence to challenge long-term seepage denials" → `--loss_type water_plumbing` returns cases with attributed water-leak conclusions + the seepage-vs-sudden-discharge investigation set.
- "how engineers distinguish hail from aging" → `--loss_type roof_wind_hail --ground wear_and_tear` returns HAAG/ASCE-7/NOAA guidance + cases with functional-vs-cosmetic conclusions.
- "documentation for hidden water damage", "tile-roof repairability", "smoke contamination evidence", "attorney package for a denied structural claim" → each resolves to filtered, cited records.

## Honest limitations
- TF-IDF is lexical; synonyms not in the text are missed (mitigated by the structured filters).
- Ranking quality tracks the underlying record quality — **only 57 records carry a genuine carrier conclusion**, so many results return loss-appropriate guidance + comparable context rather than a source-confirmed carrier position, and say so.
- Single process, in-memory; fine for 359 records, not a production service.
