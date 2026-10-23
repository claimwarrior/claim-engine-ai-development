# Batch 1 Report — Roofing & Exterior

**Version:** v0.2 · **Date:** 2026-10-16 · **Status:** produced; **awaiting review** (do not start Batch 2 until reviewed)

## Scope delivered
Four Roofing & Exterior playbooks expanded to senior-specialist depth (sections A–L), **pro-policyholder** orientation:
1. **CE-KB-PA-ROOFHAIL-001** — Hail: replacement vs. repair & functional-damage evidence
2. **CE-KB-CODE-ROOFOL-001** — Ordinance or Law: roof code-upgrade recovery
3. **CE-KB-PA-MATCH-001** — Matching / line-of-sight / discontinued materials
4. **CE-KB-DISPUTE-COSMETIC-001** — Carrier "cosmetic damage only" disputes

## Deliverables produced (file set)
| Deliverable | Location | Count |
|---|---|---|
| Expanded professional playbooks (Markdown) | `playbooks/` | 4 |
| Machine-readable records (JSON, V3 schema) | `structured-records/` | 4 (+ `_schema.md`) |
| Decision trees (AI-orchestratable) | `decision-trees/` | 4 |
| Competency tests (scored, incl. 8 adversarial) | `competency-tests/` | 24 scenarios |
| Consolidated source register | `source-register/` | 1 (74 source IDs across RH/OL/MA/CO) |
| Coverage matrix (updated) | `coverage-matrix/` | 1 |
| V0.1→V0.2 correction log | `change-log/` | 1 (21 corrections/additions) |
| Quality-control report | `quality-control/` | 1 (15-point × 4) |
| Loss×Property inventory (parallel requirement) | `inventory/` | 1 |

## Research method
Four parallel deep-research streams (one per playbook; O&L used three sub-researchers for mechanics, state code adoption, and case law). **Directly-verified primary opinions:** *Meadows West* (5th Cir.), *Cannon Falls* (8th Cir.), *Windridge* (7th Cir.), *Cedar Bluff* (Minn.). Primary statutes/regs/codes verified for FL/IA/CA/KY/OH/NE/MD + FL/CA/MN/TX code editions + IRC R905.1.2. Standards (UL/ASTM/FM/IICRC) referenced and summarized (paywalled), never reproduced.

## Headline corrections to v0.1 (full list in the change log)
- **No universal hit-count threshold**; **no standardized brittleness test**; **lab standards ≠ field tools** (Hail).
- **IRC section citations corrected** to R905.1.2 / R908; **O&L is HO-vs-CP structured**, not a simple % (O&L).
- **"Line of sight" is not the national test**; **three vault citations were auto-insurance rules (purged)**; **MN §65A.10 misattribution corrected** (Matching).
- ***Cannon Falls* corrected** — right case name, and it is **policyholder-favorable** (vacated pro-insurer judgment); present-tense limit recorded (Cosmetic).

## Honesty posture
Pro-policyholder **and** defensible: every playbook keeps explicit "carrier-may-be-right / don't push" guidance and adversarial tests, because unjustifiable positions get denied and burn credibility — defeating the goal of **approved** recovery. No fabricated authority; all legal/jurisdiction items VERIFY; all strategy items ADVISORY; human-in-the-loop for every consequential conclusion.

## Status & gate
All four playbooks = **Source-Verified** (NOT Validated). Gate to Validated: independent expert review + administer the 24 competency tests + KeyCite all cases + AHJ-confirm all code sections + pull primary text for UNVERIFIED state rules (see QC report).

## Next (do not start until Batch 1 reviewed)
**Batch 2 — Financial & Coverage:** recoverable depreciation, general-contractor overhead & profit, ALE / loss of use. Then Batch 3 (water & fire), Batch 4 (appraisal, POL/suit-limitation, BI, FEMA substantial damage). In parallel, continue the Loss×Property inventory expansion per the priority order.
