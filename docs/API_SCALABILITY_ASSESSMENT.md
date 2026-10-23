# Claim Engine — API Performance & 100,000-Case Scalability Assessment
_Prepared 2026-10-22. Based on measured performance of the existing CourtListener/RECAP pipeline + a bounded live benchmark. No purchase made, no large run started._

## TL;DR
- **The bottleneck is NOT Claude/AI and NOT the raw API speed.** The pipeline uses **no LLM at all** — classification is local regex at **$0/case**. Extraction runs at **32 pages/sec locally**. PDF downloads are **free and unlimited** (static storage, not rate-limited).
- **The real bottleneck is case DISCOVERY: the CourtListener REST search API's 1,000-requests/day rolling cap, multiplied by a low 2.7% accept rate.** That combination caps the current pipeline at **~20 evidence-qualified cases/day**.
- **Both halves are fixable for ~$0:** (1) an engineer-biased "confirmed-high-value" gate lifts accept rate from **2.7% → ~25%** (measured), and (2) **CourtListener bulk-data / database replication removes the API cap from discovery entirely.** Together these are a larger improvement than anything UniCourt offers.
- **You do not need UniCourt to fix the speed problem.** UniCourt's distinct value is **state-court coverage** (RECAP is federal-only) and normalized data — not cost or federal throughput.
- **100,000 cases _discovered_ is achievable. 100,000 cases _with usable original evidence_ is almost certainly not** — from free sources (source scarcity) or paid ones (PACER pass-through would cost ~$1.6M, far beyond $10k). This is a real-world scarcity no tool removes.

---

## 1. Measured performance (this pipeline, real numbers)

**Measured** = from prior-run logs/state or the live benchmark. **Estimated** = derived.

| Metric | Value | Source |
|---|---|---|
| Search (discovery) API latency | **7.6 s avg** (4–11 s) | Measured (benchmark, 3 calls) |
| Docket document-list API latency | **1.9 s avg** | Measured (benchmark, 8 calls) |
| PDF download throughput | **~0.66 MB/s** single-stream | Measured (benchmark) |
| Local text extraction | **32 pages/sec** (~1,900 pages/min) | Measured (112 PDFs / 3,317 pg / 104 s) |
| Classification / "AI analysis" cost | **$0** (local regex, no LLM) | Measured (pipeline design) |
| Avg document size | **2.3 MB, 28.6 pages** | Measured (112 docs) |
| Documents per accepted case | **5.6** | Measured |
| **API calls per accepted case (current)** | **49.8** | Measured (995 calls / 20 accepted) |
| Accept rate — description-based (current) | **2.7%** of resolved dockets | Measured |
| Accept rate — engineer-biased gate | **~25%** (2/8; small n) | Measured (benchmark) |
| Candidates flagged confirmed-high-value | **27%** (16/60) | Measured (benchmark) |
| **API rate limit (Tier-3 token)** | **1,000/day (rolling 24h), 250/hr, 20/min** | Measured (server 429 body) |
| API rate-limit errors in prior runs | Yes — exhausted 1,000/day via bursts | Measured (logs) |
| Cases fully processed per hour (current) | **~1–2** (API-bound) | Estimated |
| **Cases/day (current pipeline)** | **~20** | Estimated (1,000 calls ÷ 49.8) |
| Processing cost per case | **~$0** (compute only; no API/AI fees) | Measured |
| **Primary bottleneck** | **Discovery API cap × low accept rate** | Measured |

---

## 2. Where the time actually goes

Per **accepted** case (current pipeline):
- **API discovery & resolve: ~50 API calls** → at the 1,000/day cap this is the entire ceiling. Wall-clock is dominated by **rate-limit waiting**, not call latency (a call is ~2–8 s; the cap forces ~minutes of spacing).
- **Download: ~5.6 docs × ~3.5 s = ~20 s** — free, parallelizable, negligible.
- **Extraction: 5.6 docs × 28.6 pg ÷ 32 pg/s ≈ 5 s** — local, $0, parallelizable.
- **Classification / evidence & issue extraction / JSON: milliseconds** — local regex, $0.
- **OCR: rare** — only 3 of 112 docs (2.7%) needed it; the rest have text layers.
- **Claude document analysis: none** — the pipeline does not call an LLM.

**Conclusion:** >95% of elapsed time is **API rate-limit waiting during discovery**. Everything downstream (download, extract, classify, structure) is fast, local, and essentially free.

---

## 3. Can the current pipeline be accelerated? (evidence-backed)

| Optimization | Expected gain | Evidence |
|---|---|---|
| **Bulk data / DB replication for discovery** | **Removes the 1,000/day ceiling entirely** | Free Law Project provides "bulk data files and database replication" — discovery moves offline, no REST calls |
| **Engineer-biased confirmed-HV gate** | **Accept 2.7% → ~25%** → ~9× fewer calls/case | Measured benchmark (25% vs 2.7%) |
| **Dedup before download** | Avoids re-resolving the existing 359+20 | Already keyed by docket id; cheap |
| **Concurrent downloads** | ~20× download throughput | Downloads are independent, free static storage |
| **Parallel local extraction** | ~N-core speedup (32→500+ pg/s) | Extraction is CPU-bound, embarrassingly parallel |
| **Separate discovery from processing** | Lets each scale independently | Discovery = bulk/offline; processing = local workers |
| **OCR only when needed** | Already done | 2.7% of docs; sidecar fallback in place |
| **Smaller model for first-pass / Claude only for substantive** | N/A today ($0) | No LLM currently; only relevant if you add LLM-grade extraction later |
| Parallel API requests | Limited — capped by the same 1,000/day | Rate cap is account-wide |

**Net:** Scenario-B optimizations make discovery no longer API-bound and processing no longer the limit. The new ceiling becomes **how many property cases with free original evidence actually exist** in the archive.

---

## 4. UniCourt evaluation (researched; vendor-confirm flagged)

| Factor | Finding | Status |
|---|---|---|
| Enterprise API price | ~**$2,250/mo** starting on third-party listings; UniCourt itself says "contact sales" for Enterprise | **Vendor-confirm** |
| Document fees | **Pass-through**: free where the court/CrowdSourced Library is free; **PACER pass-through ($0.10/page, $3/doc cap)** otherwise | Researched (UniCourt pricing page language) |
| CrowdSourced Library | Free repeat downloads of docs it already holds (hundreds of millions) — analogous to RECAP | Researched |
| Coverage advantage | **State + federal** courts (RECAP is federal-only) + normalized party/attorney/firm data | Researched |
| Full-text search / bulk discovery | Advertised; throughput & concurrency limits not public | **Vendor-confirm** |
| Commercial / AI-processing rights, data retention | **Not public** — critical for a KB that feeds an AI product | **Vendor-confirm (blocking)** |

**Verdict:** UniCourt **expands coverage** (state-court insurance litigation RECAP can't reach) but does **not** make 100k-with-evidence cheap: if the documents aren't already in its free library, pass-through fees apply, and 100k × 5.6 docs capped at $3 ≈ **$1.68M**. Its federal-doc value largely duplicates the free RECAP archive you already use.

---

## 5. Three scenarios to 100,000 cases

Assumes ~5.6 docs/case, 28.6 pg/doc, 2.3 MB/doc. **Distinguish discovered vs. evidence-qualified.**

### Scenario A — Current CL pipeline, unchanged
- ~20 evidence-qualified cases/day (API-bound, 2.7% accept).
- **Time to 100k: ~5,000 days (~13.7 years). Infeasible.**
- Cost: ~$50/mo CL; AI $0. Limit: rate cap + low accept.

### Scenario B — Optimized CL pipeline (recommended)
- Discovery via **bulk data/replication** (no API cap) → identify all property-insurance dockets in **days**.
- Engineer-biased gate (~25% accept) + **parallel** downloads (1.29 TB at 20 streams ≈ **1–2 days**) + parallel extraction (16M pages / 32 pg/s / 16 cores ≈ **9 hours**).
- **Throughput is no longer the limit — source availability is.** Realistic yield of cases with genuine original evidence (engineer reports/estimates/denials in the free archive): **~10k–40k, not 100k** (honest estimate; the pilot showed only 27% of property dockets even have one confirmed high-value doc, and not all are free).
- **Time: ~2–4 weeks** to exhaust the free archive. **Cost: ~$50/mo CL + ~$600–1,200 one-time cloud burst + $0 AI. Well under $10k.**

### Scenario C — UniCourt Enterprise (30 days)
- Subscription fits $10k (~$2,250–$7k/mo, vendor-confirm). **But** evidence docs not in the free library incur pass-through fees → **100k original-doc pulls ≈ $1.68M**, impossible within $10k.
- Real use: add **state-court** cases and normalized data for a bounded, high-value subset.
- **Blocking unknown: commercial/AI-reuse rights** must be confirmed before any case feeds the AI KB.

---

## 6. Recommended $10,000 allocation

| Item | Amount | Why |
|---|---:|---|
| CourtListener membership (keep/upgrade; confirm bulk-data + any higher rate tier) | **$0–600/yr** | The actual bottleneck fix is free bulk data, not more API |
| Cloud burst VM (parallel download + extract + OCR workers, a few weeks) | **$600–1,200** | Turns weeks of processing into days |
| Engineering time to implement bulk-data discovery + engineer-biased gate | _(internal)_ | The 9× + cap-removal wins |
| **Optional** 1-month UniCourt Enterprise — _evaluation only_ (state-court coverage + confirm AI-reuse rights) | **~$2,250** | Only after the free pipeline is maxed; buys coverage, not speed |
| Reserve: targeted PACER/UniCourt pass-through pulls ($0.10/pg) for specific competing-engineer cases whose evidence isn't free | **~$5,000** (budget-capped) | ~5,000 premium docs at ~$1 avg; spend only where free sources fail |
| **Unspent** | **remainder** | You will likely not need most of the $10k |

**Greatest number of high-quality, source-grounded cases for lowest cost = Scenario B first, UniCourt only for coverage gaps.**

---

## 7. Direct answers

1. **What's slowing us down most?** The CourtListener REST **search/discovery API 1,000/day rolling cap × a 2.7% accept rate** (~50 API calls per accepted case). >95% of elapsed time is rate-limit waiting.
2. **Current measured speed?** **~20 evidence-qualified cases/day**; downstream processing ~32 pages/sec local at $0.
3. **How much faster, realistically?** **~9× from the engineer-biased gate** (accept 2.7%→25%, measured) and **cap-removal from bulk-data discovery** — together moving discovery off the critical path. Processing scales linearly with cores/bandwidth.
4. **Do we need UniCourt?** **No — not to fix speed.** Only if you specifically need **state-court** coverage RECAP lacks.
5. **Would $10k UniCourt solve the bottleneck?** **No.** It doesn't remove the free-source scarcity, and paid per-doc retrieval of 100k cases is ~$1.6M.
6. **Could we acquire 100k cases in 30 days?** **100k _discovered_: plausibly yes** (bulk data). **100k _with usable original evidence_: almost certainly no** — likely only ~10k–40k exist free; the rest would need ~$1.6M in pass-through fees.
7. **Could we fully process them in 30 days?** **Yes — processing is not the limit.** 16M pages extract in ~9 hours on 16 cores at $0 AI cost.
8. **Most cost-effective architecture?** Bulk-data discovery → dedup → engineer-biased gate → parallel free-archive downloads → parallel local extraction/OCR → regex classification → source-linked JSON. Add LLM only for a curated high-value subset if ever needed.
9. **Implement first?** (a) The **engineer-biased confirmed-HV gate** (already built: `v13_acquire2.py`), then (b) **bulk-data discovery** to remove the API cap.
10. **How to spend $10k?** Mostly **don't**: free bulk data + ~$1k cloud burst does the job. Hold UniCourt (~1 month, evaluation only) and a ~$5k capped reserve for targeted paid pulls of the best competing-engineer cases whose evidence isn't free.

---

## Caveats
- Engineer-biased accept rate (25%) is from a small benchmark (2/8); treat as directional, validate at n≥100.
- CL bulk-data freshness/coverage for RECAP **documents** (vs docket metadata) needs validation before committing Scenario B.
- All UniCourt pricing/terms marked **vendor-confirm** are from third-party listings, not UniCourt's contract.
- "Cases with usable original evidence" ceiling (~10k–40k) is an estimate grounded in the measured 27% confirmed-HV rate and the archive's partial PACER coverage; it could be higher or lower — a bulk-data census would pin it down at $0.
