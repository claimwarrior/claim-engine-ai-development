# Litigation Exhibit Library — forensic reports with damage photos (court-filed)

**Date:** 2026-10-17 · **Source:** CourtListener / RECAP (Free Law Project), free API. These are **publicly-filed U.S. court exhibits** pulled at zero cost.

## What this is
Real, **Level-1 court-filed** forensic engineering reports in property-insurance litigation — each containing **damage photographs + distress maps + a repair plan/scope**, tied to a real claim (carrier, claim #, date of loss), in a case where the dispute outcome is in the same docket. This is the data that can actually teach the AI to (a) read damage conditions, (b) understand how a P.E. documents causation and scope, and (c) connect that evidence to how an underpayment/denial was contested.

## Verified so far (`forensic_exhibit_library.csv` + `pdf/`)
| ID | Report | Carrier | DOL | Pages / photos |
|---|---|---|---|---|
| LEX-0001 | EFI Global **Roof Evaluation** (Nar Sripadanna, P.E.) — commercial flat roof; annotated distress map (previous patch / water ponding / air bubble / construction fold) + close-up photos | Axis Surplus | 2022-08-10 | 37 / 73 |
| LEX-0002 | Wohlscheid CE **Forensic Report + Repair Plan** (Steven Wohlscheid, P.E.) | Selective | 2025-04-01 | 39 / 71 |

`candidate_dockets_leads.csv` = **28 more real property-insurance dockets** (carriers incl. Bankers Standard, Auto-Owners, AmTrust, Liberty Mutual, Selective, Phoenix, Safepoint, Axis, State Farm) — the complaint/order docs that carry the *overturn narrative*; their report/estimate exhibits are pulled per-docket.

## How to scale (method, proven)
1. Search RECAP (`type=rd`) for property-insurance report/estimate exhibits → candidate docs with free `storage.courtlistener.com` URLs.
2. Download; count embedded images (`pdfimages -list`) → image-bearing = report/photo exhibit; read page 1 to confirm it's a forensic report/estimate.
3. Pair with the docket's complaint (initial vs demanded $) + order/opinion (outcome) = the full "how the low offer/denial was contested" story.
Rate note: CourtListener's search endpoint rate-limits (HTTP 429) — harvest in small, spaced batches.

## ⚠️ Provenance, copyright & privacy (READ BEFORE SCALING) — ADVISORY, not legal advice
- **Public record, but third-party copyrighted.** These reports are authored by engineering firms (EFI Global, Wohlscheid CE). They are public *court filings*, appropriate to **access, cite, and use as internal reference/training exemplars** — but **do not redistribute/republish** the reports wholesale, and do not present them as Claim Engine's own work.
- **PII / sensitive data present:** claim numbers, policy numbers, insured business names/addresses. **De-identify** before using any extract as training data.
- **One-sided + unadjudicated:** a filed expert report is one party's evidence; the court may accept, limit (Daubert), or reject it. Pair every report with the docket outcome; do not treat a report's conclusions as established fact.
- **Before building a large corpus or any model that could reproduce these:** get a copyright/licensing + privacy opinion from counsel. This library is a proof-of-concept + reference set, not a cleared training dataset.

## Status
Both reports: `LEVEL_1_court_filed_exhibit` / `EXPERT_REVIEW_REQUIRED`. Registered under acquisition; not yet mined into structured causation/repairability records (next step: extract the forensic reasoning + damage-condition labels, de-identified).
