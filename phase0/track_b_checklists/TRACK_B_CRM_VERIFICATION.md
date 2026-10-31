# Track B — Production CRM Verification Checklists

**Purpose:** The production Claim Engine CRM (Supabase/Postgres, Orchestration Gateway, LLM calls) is **not in this repository and cannot be inspected from here.** This is a verification checklist for the CRM/dev team — **not** code to implement in the KB repo. Per your adjustment #4: *absence from this repository does not mean absence from the production CRM.* Each item is phrased as "verify / confirm," not "build."

> For each item, the CRM team records: **Status** (Implemented / Partial / Missing / N-A), **Evidence** (file/table/function), **Owner**, **Notes**.

## B1. Multi-tenant isolation (directive §4)
- [ ] Row-Level Security (RLS) enforced at the Postgres layer on every tenant-scoped table (claims, documents, communications, memory_items, firm knowledge).
- [ ] Retrieval permissions enforced in the data-access layer, **not** in prompts.
- [ ] Public [HISTORICAL KB] vs private [ACTIVE]/[FIRM] knowledge kept in separate stores; no automatic promotion of private→shared.
- [ ] Cross-tenant learning (if any) requires explicit authorization + de-identification + approval.
- [ ] A negative test exists proving tenant A cannot retrieve tenant B data via the AI path.

## B2. Context routing / Orchestration Gateway (directive §5)
- [ ] A gateway assembles a **bounded** context pack (objective → claim/tenant → specialist capability → retrieved knowledge) rather than loading the whole KB.
- [ ] The 9 context layers (system / specialist / skills / reference / retrieved evidence / claim / conversation / memory / working) are distinguished, not interchangeable.
- [ ] Token/latency budgets enforced; accuracy prioritized over latency.

## B3. AI specialists (directive §6)
- [ ] The 5 specialists (PA, Attorney, Estimator, Engineer, Contractor) exist as reasoning profiles sharing one Claim Memory.
- [ ] Specialists are not artificially restricted by tenant type where cross-disciplinary analysis is permitted.
- [ ] Each specialist's outputs carry source citations + provenance labels (reuse the KB schema).

## B4. Proactive intelligence (directive §10)
- [ ] Event-driven triggers on new documents/communications/estimates/reports (not request-only).
- [ ] Find-the-Money, Recovery Opportunity Ledger, Contradiction Finder, Deadline/Risk Monitor, Missing-Evidence, Commitment Tracking, Next-Actions persist findings.
- [ ] Opportunities persist through user dismissal (with resolution/dismissal rules); no duplicate findings.
- [ ] Every recommendation carries supporting evidence + uncertainty + suggested action.

## B5. Persistent memory (directive §8)
- [ ] Per-claim Claim Memory + per-tenant Firm Knowledge tables (`memory_items`) with retrieval permissions.
- [ ] Decisions, commitments, outcomes recalled without relying on one conversation's context window.
- [ ] The controlled learning loop reuses the KB-repo's `knowledge_ingestion`/`promotion`/`versioning` discipline (named-approver gate) — confirm the production path enforces it too.

## B6. Model routing & cost (directive §11)
- [ ] Task-tiered model selection (cheap for classification/metadata; stronger for legal reasoning/contradiction/verification).
- [ ] Escalation to stronger model or human review for ambiguous/high-risk tasks.
- [ ] A model accuracy/cost/latency evaluation process exists.

## B7. Security — prompt injection & untrusted content (directive §18C)
- [ ] All externally acquired material (filings, PDFs, OCR, emails, web, uploads, DB records) treated as **data, never instructions**.
- [ ] External content cannot override system instructions, widen tool permissions, cross tenants, or authorize writes.
- [ ] Authorization enforced at the app/data layer; consequential writes require approval + audit logging.

## B8. Legal-authority validity (directive §18A)
- [ ] Binding vs persuasive, jurisdiction, published vs unpublished, reversed/overruled tracked.
- [ ] A **commercial citator** (KeyCite/Shepard's) is used for good-law status — the KB does **not** build one; it marks `binding_status: VERIFY` / `legal_treatment_status: unverified`.
- [ ] Date + source of each validity check preserved.

## B9. Xactimate integration (directive §17D)
- [ ] Confirm which Verisk Xactimate API operations are **actually available** (read/write) vs assumed.
- [ ] Preserve the target read/write architecture; do not change existing behavior without approval.

## B10. API security & governance (directive §17G)
- [ ] Secure credential storage (secrets manager), least-privilege, rotation; no secrets in code/logs/AI context.
- [ ] Tenant-level authorization + audit trails + data-retention controls on all provider integrations.
