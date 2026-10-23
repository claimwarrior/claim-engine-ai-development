# Claim Engine — Project Context

> Development handoff context for continuing Claim Engine's claim-case intelligence work in the cloud
> (Claude Code for development, Codex for independent review, the Claim Warriors developer for integration).
> This repository contains **code + de-identified knowledge-base deliverables only** — no original court
> PDFs, no datasets, no credentials, no customer data.

## 1. Purpose & architecture
**Claim Engine** is a pro-policyholder property-insurance **claim intelligence knowledge base**. It mines
historical property-insurance **litigation** (public CourtListener/RECAP records) to learn how carriers
deny or underpay claims and what evidence overturns those positions, then exposes that knowledge for the
production Claim Engine AI (AI Chat / AI Inspection / AI vs. Carrier) to use when analyzing a live claim.

It is **not** a standalone app and **not** the CRM. It is a RAG-style knowledge layer: structured records
+ retrieval code + reasoning *instructions* that the client's existing AI stack wires to its own LLM.

**Honesty spine (non-negotiable):** never fabricate data, counts, carrier positions, expert findings,
evidence, or outcomes; an allegation is never a court finding; a prayer for relief is never an outcome;
policy wording is never a carrier conclusion. Every proposition carries a source citation and a provenance
label (`SOURCE_EXTRACTED` / `AI_DERIVED`); nothing is labeled expert-verified. Extraction completeness is
tracked separately from verification.

Pipeline (each stage independent, resumable, checkpointed):
```
Discover → Qualify → Resolve → Download → Read → Extract → Structure → Index
```

## 2. CourtListener acquisition & extraction pipeline
- **Discovery:** two paths. (a) REST `search?type=rd` (rate-limited); (b) **bulk data** — stream the free
  `dockets` CSV from `s3://com-courtlistener-storage/bulk-data/` and filter to insurance litigation
  offline (0 API calls). Bulk files are CC Public Domain.
- **Qualification:** a configurable 10-signal high-value filter (`pipeline/hv_filter.py`) ranks candidates
  by evidence indicators (engineer/forensic reports, denial/coverage letters, estimates, expert opinions,
  court technical findings). **Titles/descriptions are used for ranking only.**
- **Resolution:** one REST `recap-documents` call per docket returns the available documents + storage
  paths. Downloads come from free static storage (not rate-limited).
- **Reading (read-first):** `pipeline/v13_readfirst.py` extracts full text (poppler `pdftotext`, OCR
  fallback via tesseract), classifies each document **by content**, and assigns a processing status
  (FULLY_READ / PARTIALLY_READ / OCR_REQUIRED / OCR_FAILED / INACCESSIBLE / NOT_RELEVANT).
- **Extraction:** a 12-type statement classifier (`pipeline/classify13.py`) — CARRIER_STATEMENT,
  COURT_REPORTED_CARRIER_POSITION, CARRIER_ENGINEER_OPINION, INDEPENDENT_ENGINEER_OPINION,
  ENGINEER_OPINION_UNSPECIFIED, POLICYHOLDER_ALLEGATION, EXPERT_OPINION, INSPECTION_OBSERVATION,
  ESTIMATE_FINDING, POLICY_LANGUAGE, COURT_FINDING, COURT_PROCEDURAL_RULING, DOCUMENTED_OUTCOME,
  OTHER_SUBSTANTIVE_SOURCE_FACT. Speaker is inferred only from document text/context, never from the
  filing party. Strict exclusions drop attorney headers, prayers-for-relief, policy-as-carrier,
  deposition questions, and allegation-as-engineering.
- **Rate limits (CourtListener Tier-3 token):** 20/min, 250/hour, **1,000/day enforced as a rolling 24h
  window** (the dashboard shows calendar-day counts that do not match the throttle). Acquirers pace ≥15s
  between calls. Document downloads do **not** count against the quota.

## 3. Knowledge-base versions & deliverables (in `knowledge-base/`)
- **v1.0** — operational KB: schema, 359 claim-intelligence records (6 dimensions + 6 separated knowledge
  categories), relationships, playbooks, pure-Python TF-IDF retrieval prototype, docs.
- **v1.1** — evidence-grounded reasoning engine: issue-level extraction, an evidence gate (CHALLENGE /
  CARRIER-POTENTIALLY-SUPPORTED / INSUFFICIENT), provider-neutral LLM adapter with deterministic fallback,
  ingestion/promotion/versioning (6 provenance states; promotion requires a named approver).
- **v1.2 / v1.2.1** — developer handoff package (12→15 folders): historical case intelligence (359),
  issue intelligence (424), **3,008 evidence propositions** (11 types, de-identified), evidence
  relationships (689), reusable intelligence, source manifest (509 docs hashed), per-case completion
  manifest (FULLY/PARTIALLY/SOURCE_LIMITED/REFERENCE_ONLY/SOURCE_UNAVAILABLE). All 12 completeness checks
  pass.
- **v1.3 Expansion** — evidence-first expansion on new cases with full read-first processing + source
  traceability files (DOCUMENT_PROCESSING_STATUS, CASE_TO_DOCUMENT_MAPPING, ISSUE_TO_SOURCE_MAPPING,
  EVIDENCE_SOURCE_REFERENCES). Namespaced IDs (CE-CASE-*, CE-PROP3-*, CE-ISSUE3-*, CE-REL3-*) so it merges
  into the main KB without collision.
- **Bulk-Discovery v1.0** — the bulk-data discovery pipeline + benchmark (see §5).

## 4. Benchmark findings & performance limitations
- Local text extraction: **32 pages/sec, $0, no LLM** (classification is regex). Not a bottleneck.
- REST search pipeline: **~49.8 API calls per accepted case** at ~2.7% description-based accept →
  **~20 cases/day** (quota-bound). Engineer-biased gating raises accept to **~25%**.
- Download throughput is **environment-bound** (sandbox ~1 MB/s single-stream, ~7.5 MB/s parallel-chunked);
  a same-region cloud VM is estimated at 50–100+ MB/s. Not a CourtListener limit.
- **Primary bottleneck = discovery + qualification under the REST rate cap**, not AI and not processing.

## 5. Bulk-discovery implementation status
- Working and benchmarked. Measured on a real 80 MB slice of the 5.1 GB `dockets` file:
  **13,886 rows/sec parse, 21,694 insurance candidates / 80 MB (0 API calls)** →
  extrapolated **~1.39M insurance candidates** from the full file in ~86 minutes.
- End-to-end Pipeline B (bulk → 1 REST resolve/docket → download): **25% accept, 4.0 API calls/accepted
  (vs 49.8), ~250 accepted/day.**
- **Critical constraint:** the bulk bucket has `dockets` but **not** `docket-entries` or `recap-documents`,
  so per-docket **resolution still needs 1 REST call** (the new bottleneck). The decisive unlock for
  100k-scale is **Free Law Project database replication** (negotiated; includes those tables → fully
  offline, 0 API). UniCourt is only justified for **state-court** coverage (RECAP is federal) and its
  commercial/AI-reuse rights are unconfirmed.

## 6. Known bugs, limitations & incomplete work
- **Loss-type at discovery is unreliable** — carrier names contain "Fire"/"Casualty"; real loss type must
  come from reading documents (handled downstream, flagged `unknown_needs_documents`).
- **Case names missing from REST `type=rd` search** — must enrich via the `/dockets/<id>/` endpoint
  (quota-gated); some bulk-discovered cases carry the public case name from the bulk file instead.
- **Competing engineer-vs-engineer disputes are rare** in the pilot set (0 of 20) — the highest-value
  target; engineer-biased acquisition is aimed at raising this.
- **Source availability is the real ceiling** — likely only ~10k–40k genuinely evidence-rich insurance
  cases exist free; 100k "with original evidence" is not achievable from free sources alone.
- **OCR** depends on tesseract being installed (external binary); ~3% of documents need it.
- The v1.3 pilot acquisition of the remaining ~80 cases is **incomplete** (was quota-gated).
- Accept-rate numbers (25%) are from small samples — **validate at n≥100**.
- Bulk-data **document** coverage (vs docket metadata) is **unverified** and should be confirmed before
  committing to the bulk-only path.

## 7. Next development priorities
1. Run the **full bulk census** (free, ~86 min) to enumerate the real insurance-case universe and pin the
   evidence-rich ceiling.
2. **Pursue Free Law Project database replication** (removes the resolve API cap — the top lever).
3. Improve **offline candidate ranking** (prioritize commercial-party cases) to lift resolve-accept.
4. Finish the **v1.3 pilot** (remaining ~80 evidence-first cases) once quota/replication allows.
5. Add **competing-technical-evidence** detection quality + validate accept rates at scale.
6. Optional: LLM-grade extraction on a curated high-value subset (currently all regex, $0).

## 8. Integration requirements for the main Claim Engine CRM
- The KB is consumed as **data + retrieval code + reasoning instructions**, not as a service. Records use
  stable, namespaced IDs and the v1.2/v1.3 schema; they index into the existing TF-IDF retrieval
  component with no code changes.
- Output must stay **source-cited and provenance-labeled**; the CRM must preserve the four source
  categories ([ACTIVE] / [HISTORICAL KB] / [GENERAL] / [AI]) and never merge them.
- The developer wires retrieval results to the production LLM; this repo deploys **no** LLM, auth, tenant
  management, or CRM — those remain in the production system.
- The large source corpus (original PDFs, datasets) is **not** in this repo; it is reproducible from
  public CourtListener per `SOURCE_DATA_MANIFEST.md`, keyed by stable document IDs + hashes.
