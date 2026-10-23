# Phase 8 & 9 — 100,000-Case Scaling Model + $10,000 Plan
_Projections use MEASURED throughput (this sandbox) with stated assumptions. Cloud figures are extrapolations and labeled as such._

## Measured inputs
| Stage | Measured rate | API cost |
|---|---|---|
| Discovery (bulk dockets) | 7.5 MB/s download (6× parallel), **13,886 rows/s parse** | **0** |
| — full dockets file (5.1 GB, ~62M rows) | ~11 min download + ~75 min parse = **~86 min full census** | **0** |
| — insurance candidates found | **~1.39M** (extrapolated; 21,694 per 80 MB measured) | 0 |
| Resolution (REST recap-documents) | 1 call/docket, ~1.9 s latency, paced 15 s (cap-safe) | **1 API/docket** |
| Resolve accept rate (bulk candidates) | **~25%** (measured, small n) | — |
| Download (free storage) | 7.5 MB/s in-sandbox; **50–100+ MB/s cloud (est.)** | 0 |
| Extraction | **32 pages/s** local, $0, **no LLM** | 0 |
| Avg case | 5.6 docs, 160 pages, ~13 MB | — |

## The bottleneck MOVED
Bulk data removes **discovery** as a constraint. The new hard limit is the **REST resolution cap** (1 `recap-documents` call per docket, 1,000/day on the current token). Everything after resolution — download, OCR, extraction, intelligence — is local, parallel, and ~$0.

## Targets (kept distinct)
| Target | Time | API | Cost | Binding constraint |
|---|---|---|---|---|
| **10,000 DISCOVERED** | minutes (subset of one census) | 0 | ~$0 | none |
| **100,000 DISCOVERED** | **~86 min** (one full census) | 0 | ~$0 | none — solved |
| **10,000 ACCEPTED evidence-rich** | resolve 10k/accept-rate dockets ÷ 1,000/day ≈ **40 days** | ~40,000 calls | ~$0 API + small cloud | **REST resolve cap** |
| **100,000 FULLY PROCESSED evidence-rich** | resolve-bound: **400 days** at 1,000/day (**~80 days at a 5,000/day membership**) | ~400,000 calls | see below | **REST resolve cap + real source availability** |

**Does 100k evidence-rich even exist?** Of ~1.39M insurance candidates, only a fraction carry engineer/estimate/denial PDFs in free RECAP. At the measured resolve-accept rate this implies a **theoretical free-archive ceiling on the order of 10k–40k genuinely evidence-rich cases** (could be higher with better candidate ranking; a full census pins it down at $0). **100k with original evidence is unlikely from free federal sources alone.**

## What scales horizontally vs. what doesn't
- **Horizontal (easy):** download, OCR, extraction, intelligence — add cloud workers.
- **NOT horizontal on the free token:** REST resolution (account-wide 1,000/day). Fixes: (a) a **Free Law Project membership** with a higher daily limit, or (b) **FLP database replication** (negotiated, likely free/low-cost) which includes the `docket_entries` + `recap_documents` tables — **this removes the resolve API call entirely and makes the whole pipeline offline/0-API.** Pursuing replication is the single highest-leverage move.
- **Immovable:** genuine availability of original evidence documents in the public archive.

## Processing cost at 100k (NOT the bottleneck)
- Download: 100k × 13 MB = **1.3 TB** — cloud parallel ~hours–2 days.
- Extraction: 16M pages ÷ 32 pg/s ÷ 16 cores ≈ **9 hours**, **$0 AI** (regex).
- Storage: ~1.3 TB PDFs + small JSON — ~$30/mo object storage.

## $10,000 allocation
| Item | Amount | Notes |
|---|---:|---|
| Bulk data access | **$0** | Public, CC Public Domain |
| **Pursue FLP database replication** (removes resolve API cap) | **$0–low** (negotiated) | Highest leverage; confirm terms + commercial/AI rights |
| FLP membership upgrade (if not replicating) — higher REST/day | **~$0–600/yr** | Confirm the daily limit it grants |
| Cloud burst VM, same AWS region as the bucket (download + OCR + extract workers) | **$500–1,500** | Turns weeks into days |
| Object storage (~1.3 TB) | **~$30–100/mo** | |
| OCR (tesseract) | **$0** | |
| AI extraction | **$0** (regex) | Budget only if you later want LLM-grade extraction on a curated subset |
| Reserve: targeted PACER pulls ($0.10/pg) for must-have docs not in free RECAP | **~$3,000–5,000** capped | Spend only where free fails |
| **Recommended initial production-run cap** | **$500–1,000** | First 5–10k accepted cases, then measure and scale |

**When UniCourt becomes justified:** only when you need **state-court** insurance litigation at volume (RECAP and FLP replication are federal). Confirm UniCourt's commercial/AI-reuse rights first — still a blocking unknown.

## Bottom line
Bulk data **solves discovery for $0**. The remaining limits are the **REST resolve cap** (fixable via FLP membership/replication) and the **real scarcity of free original evidence** (no tool removes it). Spend little now: pursue replication, run a small cloud burst, and reserve most of the $10k for targeted paid pulls only where the evidence isn't free.
