# Phase 6 — Controlled Benchmark: Pipeline A vs Pipeline B
_Same selection criteria (property-insurance, engineer/estimate/denial-bearing). Measured this session; estimates labeled._

## Pipelines
- **Pipeline A — REST search workflow:** CourtListener `search?type=rd` discovery → resolve → download. (Measured over the prior 995-call acquisition + the earlier REST benchmark.)
- **Pipeline B — Bulk-data discovery:** free `dockets` bulk CSV → offline insurance filter → 1 REST `recap-documents` call/candidate → concurrent download. (Measured this session.)

## Results

| Metric | Pipeline A (REST search) | Pipeline B (bulk + resolve) |
|---|---|---|
| Candidates discovered / min | ~40 per search call, API-bound (~160/min at 15 s pacing) | **~18,600 insurance candidates/min, 0 API** (13,886 rows/s × 2.24%) |
| Candidates filtered / min | API-bound | **offline, ~instant** |
| **API calls per accepted case** | **49.8** (measured) | **4.0** (measured) |
| Discovery API calls | most of the 49.8 | **0** |
| Accept rate | 2.7% (desc-based) / ~25% (engineer-biased search) | **25%** (raw bulk candidates) |
| Cases with downloadable docs | varies | 6 of 24 resolved |
| **Accepted cases / hour** (API-bound at 1,000/day) | ~0.8/hr (~20/day) | **~10/hr (~250/day)** |
| PDFs downloaded / hour | ~3,000 (free storage, in-sandbox) | ~3,000 in-sandbox / ~75k–150k cloud (est.) |
| Pages processed / hour | ~115,000 (32 pg/s) | same (shared Stage E) |
| Fully extracted cases / hour | processing not the limit | processing not the limit |
| Cost per accepted case | ~$0 | ~$0 |
| Cost per fully extracted case | ~$0 | ~$0 |

## Interpretation (honest)
- **Discovery:** Pipeline B wins decisively — **~18,600 candidates/min at 0 API** vs Pipeline A's API-bound trickle. The search bottleneck is gone.
- **Qualification:** Both are gated by the **1,000/day REST resolve cap**. Pipeline B spends only **~4.0 calls/accepted** (vs A's 49.8) because it pays **0 for discovery** — a **~12× improvement** in accepted-cases/day on the same token.
- **Better than expected:** property-ranked bulk candidates resolve-accept at **~25% — on par with engineer-biased search**, even though document descriptions aren't visible offline. The misses are thin dockets (complaint/answer only, 1–3 docs). Headroom remains via (a) better **offline ranking** (commercial parties), and (b) **FLP replication**, which would expose docket entries offline and drop the resolve call to **0**.
- **Net:** Use **bulk discovery** to enumerate the universe and feed a steady resolve queue; use **engineer-biased search** for fast targeted evidence-rich pulls; pursue **replication** to remove the resolve cap for 100k scale.
