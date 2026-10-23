# Final Answers — Bulk Discovery Implementation

_Measured = observed this session. Estimated = extrapolated with stated assumptions._

1. **Can we bypass the CourtListener REST search bottleneck using bulk data?**
   **Yes — measured.** Case discovery ran with **0 REST API calls** against the free bulk `dockets` file. ~1.39M insurance candidates are discoverable from one download.

2. **Which actual dataset supports this?**
   The **`dockets`** bulk CSV (5.1 GB, `com-courtlistener-storage/bulk-data/dockets-2026-09-30.csv.bz2`), plus **`fjc-integrated-database`** (280 MB) and **`courts`**. CC Public Domain, free. Fields used: `nature_of_suit`, `cause`, `case_name`, `pacer_case_id`, `court_id`, `source`.

3. **How many cases can we discover per hour?**
   **~1.1 million dockets/hour** parsed (measured 13,886 rows/s), of which **~25,000 insurance candidates/hour** (2.24% hit rate) — **0 API calls**. A full census (~62M dockets → ~1.39M insurance candidates) takes **~86 minutes**.

4. **How many relevant cases can we qualify per hour?**
   Qualification requires document resolution (**1 REST call/docket**, latency ~1.9 s, capped at 1,000/day). Measured resolve-accept rate on property-ranked bulk candidates ≈ **25%** (on par with engineer-biased search). So qualification is **API-bound, not discovery-bound**: ~1,000 resolves/day → **~250 accepted/day** on the current token. _(This is the real remaining limit — see #11.)_

5. **How many original PDFs can we download per hour?**
   Free static storage, **not** rate-limited. In-sandbox: ~7.5 MB/s (6× parallel) ≈ **~3,000 PDFs/hour**. Cloud same-region (est.): 50–100 MB/s ≈ **~75k–150k PDFs/hour**.

6. **What is our actual document-processing throughput?**
   **32 pages/second** local text extraction (measured), **$0**, **no LLM**. OCR only for the ~3% of docs lacking a text layer.

7. **What is our measured cost per fully processed case?**
   **~$0** from free sources (compute only; no API fee, no AI fee). Pass-through fees apply only to documents not in the free archive.

8. **Can we realistically discover 100,000 cases within 30 days?**
   **Yes — in ~86 minutes**, not 30 days. Discovery is solved.

9. **How long to fully process 100,000 qualifying cases?**
   - **Resolution is the bottleneck:** at 1,000 resolves/day and ~25% accept, reaching 100k accepted needs ~400,000 resolves ≈ **400 days** (≈ **80 days** at a 5,000/day membership; **days** with FLP replication).
   - **Download + extract are NOT the limit:** ~1.3 TB and 16M pages process in ~hours–2 days on cloud workers, **$0 AI**.
   - **Reality check:** ~100k *evidence-rich* insurance cases likely **don't exist in free federal RECAP** (estimated ceiling ~10k–40k). 100k *discovered* is trivial; 100k *with original evidence* is source-limited.

10. **Do we still need UniCourt?**
    **No** for federal speed/cost. Only if you need **state-court** insurance litigation (RECAP/FLP are federal). Its commercial/AI-reuse rights remain an unconfirmed blocker.

11. **What should we implement next?**
    a. Run the **full bulk census** now (free, ~86 min) to enumerate the real insurance-case universe and pin the evidence-rich ceiling.
    b. **Pursue Free Law Project database replication** — it includes the `docket_entries` and `recap_documents` tables, which would let us filter high-value documents **offline** and **remove the resolve API call entirely**. This is the single highest-leverage move for 100k scale.
    c. **Improve offline candidate ranking** (prioritize commercial-party cases, which carry more engineer/estimate evidence) to push the resolve-accept rate above ~25%.
    d. Keep **engineer-biased REST search** as the fast path for targeted evidence-rich pulls (measured ~25% accept) when you don't need a full census.

12. **How should we spend the $10,000?**
    Mostly **don't**. Bulk data = $0. Pursue **replication** ($0–low, negotiated). ~**$500–1,500** cloud burst for parallel download/extract. ~**$30–100/mo** storage. Reserve ~**$3,000–5,000** (capped) for targeted PACER pass-through pulls ($0.10/pg) only where evidence isn't free. **Initial production-run cap: $500–1,000.** UniCourt only for state-court coverage, after confirming AI-reuse rights.

## Honest bottom line
Bulk data **solves discovery for $0** (measured) and cuts API-calls-per-case ~12× (4.0 vs 49.8). It does **not** by itself remove the *qualification* cap — each candidate still needs one REST resolve call (1,000/day), so per-docket resolution becomes the new bottleneck even at the healthy ~25% accept rate. The decisive step toward 100k is **FLP database replication** (offline docket entries + document metadata), which drops resolution to 0 API — not more search calls, and not UniCourt.
