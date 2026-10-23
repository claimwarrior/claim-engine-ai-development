# Claim Engine — Knowledge Quality Audit (CLEAN pass)

**Date:** 2026-10-16 · **Scope:** every file in `claim-engine-knowledge-bank/` · **Method:** full filesystem census + deterministic classification (`claim_engine_cleaned_knowledge.jsonl`, one record per artifact).

> This audit classifies what actually exists on disk. It does **not** upgrade any status. Nothing in the bank is above **Source-Verified**; the Phase-2/Phase-3 intelligence is **AI-authored / source-referenced** and **not expert-approved**.

## Tier tallies (69 artifacts)

| Tier | Files | Size | Meaning |
|---|---:|---:|---|
| **ACTIVE** | 10 | 0.2 MB | Authored, cited playbooks (Source-Verified; NOT Validated). Usable as the knowledge core. |
| **SUPPORTING** | 32 | 11.4 MB | Framework scaffolding — schema, inventories, decision trees, competency tests, source registers, QC, master PDF/JSON, acquisition analyses. |
| **RAW** | 19 | 291.3 MB | Real acquired datasets + public-domain technical PDFs. Empirical evidence layer; not yet transformed into knowledge. |
| **BACKLOG** | 4 | 2.3 MB | 10,000-scenario research registry + scenario inventory. Templates mapped to 24 foundational playbooks — a to-do list, **not** authored knowledge. |
| **ARCHIVED** | 4 | 6.1 MB | Superseded partial PDFs (Batch-1, Batch-3, All-Losses, Complete-v0.2) — now covered by `Claim-Engine-Knowledge-Bank-FULL.pdf` + `-MASTER.json`. Kept for history; removed from active retrieval. |

## Cross-cutting flags (tags, not separate files)

- **VERIFICATION-REQUIRED** — every legal/jurisdiction statement in the playbooks and in the new `property_insurance_legal_research.jsonl` / `claim_failure_intelligence.jsonl` is VERIFY-by-state + KeyCite-before-use.
- **OUT-OF-SCOPE** — the **visual contents-assessment** capability within `CE-KB-PP-CONTENTS-001` is excluded from the current visual-inspection build (the written coverage/valuation knowledge stays ACTIVE).
- **LICENSE-RESTRICTED** — RoofD (no license declared), xBD / RoofNet companion imagery (CC-BY-NC-SA-4.0 = non-commercial), NFPA/IBHS/BSC (copyright; cite, don't reproduce), DesignSafe PRJ-5700 (gated). Documented, not circumvented.

## ACTIVE playbooks (the 10)
Roofing/exterior: ROOFHAIL-001, CODE-ROOFOL-001, MATCH-001, DISPUTE-COSMETIC-001. Interior: PA-WATER-001, PA-FIRE-001, PA-FIRESMOKE-001, PA-MOLD-001, ENG-STRUCT-001, PP-CONTENTS-001. All **Source-Verified**, A–L structure + source registers; **expert review + administered competency testing still required** before "Validated."

## Honest gaps
- Coverage is deep only in roofing hail-family + interior water/fire; the other 18 foundational playbooks (exterior/detached, ALE/BI, snow, freeze, flood, sewer, tornado, lightning, tree-impact, vandalism, explosion, wind, vehicle-impact, theft, contamination, hurricane, equipment-breakdown, ice-dam) are **inventoried, not authored**.
- RAW datasets are not yet linked to playbooks via a causation knowledge graph (Phase-2 Program-3 work).
- No independent benchmark scores exist (none fabricated).
