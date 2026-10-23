# Claim Engine — Professional Knowledge Bank

**Version:** v0.2 (in progress) · **Started:** 2026-10-16 · **Owner:** Director of Professional Knowledge Development (role)
**Status of this repository:** knowledge *content* production. **No CRM code, no database tables, no application logic, no final developer-handover package** live here. These are editable knowledge records intended for eventual ingestion into Claim Engine's knowledge layer.

---

## 1. What this is

This directory holds the **authored, source-verified professional knowledge** that powers Claim Engine's AI specialists. It is the concrete realization of the knowledge layer specified in the architecture docs — the playbooks, decision trees, dispute records, source register, competency tests, and coverage matrix that an AI specialist reasons *from*.

It is **not** a description of how a knowledge base should work (that is the V3 architecture). It is the knowledge itself.

### Honest status discipline

Every record carries an explicit review status. **No record is "Validated" or "Expert-Approved" until a qualified human has reviewed it and it has passed competency testing.** The lifecycle statuses (Part 6 of the V0.2 directive) are:

`Research Draft → Source-Verified → Expert Review Required → Expert-Approved → Competency-Tested → Validated → Needs Revalidation`

Until a playbook reaches **Expert-Approved**, it must not drive an auto-asserted recommendation in production — it may inform *proposed, evidence-cited, human-reviewed* opportunities only. Every legal/jurisdiction item is flagged **VERIFY** (confirm against the governing policy + current law of the loss state); every legal-strategy item is **ADVISORY** (not legal advice — licensed-attorney review).

The honesty spine from the architecture applies to every record: substantiate **legitimate, policy-supported, defensible** recovery only — never inflation; present when the **carrier may be right**; never fabricate a citation, standard, threshold, deadline, or policy provision; flag unknowns as unknown.

---

## 2. Directory structure

```
claim-engine-knowledge-bank/
├── README.md                     ← this file
├── source-register/              ← every cited source with full traceable metadata
├── playbooks/                    ← human-readable professional research records (Markdown)
├── structured-records/           ← machine-readable JSON aligned to the V3 playbook schema
├── decision-trees/               ← structured, AI-orchestratable decision logic
├── carrier-disputes/             ← two-sided carrier-dispute records
├── competency-tests/             ← ≥5 scored test scenarios per playbook (incl. adversarial)
├── coverage-matrix/              ← Specialist Competency Coverage Matrix (10 V3 dimensions)
├── quality-control/              ← per-batch QC reports (15-point checklist)
├── change-log/                   ← V0.1→V0.2 correction log
├── batch-reports/                ← per-batch production summaries
└── inventory/                    ← Loss-Type × Property-Type knowledge-scope inventory
```

---

## 3. How a record maps to the V3 architecture

| This repo | V3 architecture concept |
|---|---|
| `playbooks/*.md` | Structured professional playbook library (V3 §01) — human-readable form |
| `structured-records/*.json` | The same playbook as a machine-readable record on the V3 schema (V3 §01 record format) |
| `decision-trees/*` | The investigation/decision logic the Specialist Collaboration + next-best-action engines traverse |
| `carrier-disputes/*` | Carrier Dispute Intelligence records (V3 §03) — both carrier and insured positions |
| `source-register/*` | The citation backbone enforced by Knowledge Validation (V2 Spec S2) |
| `competency-tests/*` | The competency evaluation that gates "Validated" status (V3 §06, V2 Spec S7) |
| `coverage-matrix/*` | The Specialist Competency Coverage Matrix (V3 §06) — 10 dimensions × 5 statuses |

Each playbook is a **`firm_knowledge` candidate at `scope = 'ce_global'`** entering the knowledge-promotion lifecycle defined in V2 Spec S2 (Discovered → Candidate → Evidence-Review → Expert-Review → Approved → Published → Monitored). It does **not** auto-publish.

Governing reference docs (not duplicated here): **Claim Engine Master Architecture**, **V2 Technical Implementation Supplement**, **V3 Knowledge Depth & Competency Architecture**, **Knowledge Bank Build v0.1**.

---

## 4. Ingestion contract (for eventual engineering, not built here)

When Claim Engine engineering is ready to ingest these records:

1. **Source of truth** = the `structured-records/*.json`. The `.md` playbooks are the human-review surface; the two must agree (QC check #12).
2. Each JSON validates against the V3 playbook schema (see `structured-records/_schema.md`).
3. **Nothing** is promoted to an executable AI rule while `review_status` is below `Expert-Approved`. Qualifications and professional-review requirements travel *with* the record — they are not stripped on ingestion.
4. Source references resolve against `source-register/`. A record with an unverified or missing source for a material assertion fails validation.
5. Jurisdiction-specific nodes carry `jurisdiction` + `last_verification_date`; stale nodes surface to Knowledge Freshness monitoring.

---

## 5. Production status

| Batch | Scope | Status |
|---|---|---|
| **1** | Roofing & Exterior — hail replace/repair, Ordinance & Law, matching, cosmetic-only | **In production (v0.2)** |
| 2 | Financial & Coverage — recoverable depreciation, O&P, ALE/loss of use | Pending Batch 1 review |
| 3 | Water & Fire — sudden-vs-gradual water, smoke/soot migration | Pending |
| 4 | Procedure & Commercial — appraisal, POL/suit-limitation, BI/extra expense, FEMA substantial damage | Pending |
| Parallel | Loss-Type × Property-Type Knowledge Inventory (full scope) | **Drafted** — see `inventory/` |

See `batch-reports/` for per-batch detail and `coverage-matrix/` for the live competency picture.

> Batches are produced and reviewed **one at a time** (V0.2 Part 9). Batch 2 does not begin until Batch 1 is produced and reviewed.
