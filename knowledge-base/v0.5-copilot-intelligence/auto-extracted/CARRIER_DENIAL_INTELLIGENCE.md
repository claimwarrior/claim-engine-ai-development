# Carrier Denial Intelligence — aggregate from 478 real litigated property-insurance cases

**Source:** auto-extracted (de-identified) from filed forensic/estimate exhibits in 478 CourtListener/RECAP property-insurance cases · updated 2026-10-19
**Method:** keyword + conclusion-zone sentence extraction over report text. **Status:** data-grounded aggregate; per-case framing PENDING_EXPERT_REVIEW. Not legal advice.

> **Data-integrity note (2026-10-19):** The set was reduced from 495 to **478** after two full-text contamination sweeps removed **17 non-property cases** that had slipped through the keyword harvest gate: 1 COVID airline mask-mandate case (with 884 bogus "photos"), 2 fire-*apparatus* (fire-truck) antitrust MDL exhibits, 4 securities matters, 3 patent cases, 2 trademark cases, 3 copyright cases (one where "hurricane" was only the plaintiff company's name, *Hurricane Electric LLC*), and 1 IP/advertising-injury coverage dispute. 73 further cases flagged as "near-zero extractable text" were verified as legitimate **image-heavy** reports (scanned forensic reports, 8–39 damage photos each) and **kept**. Removals stripped ~2,000 non-damage images from the photo index. Quarantined cases are recoverable, not destroyed. All counts below are post-cleanup.

## How often each carrier denial/limitation ground appears (n=478)

| Denial ground | Cases | % | Claim Engine implication |
|---|---:|---:|---|
| **Excluded cause / not covered / wholly denied** | 236 | 49% | Most common. Pull the exact exclusion + check "wholly denied" vs partial (appraisal pivot). |
| **Maintenance / neglect / faulty** | 198 | 41% | Carrier shifts cause to owner upkeep. Rebut with event timeline + pre-loss condition. |
| **Installation / workmanship / manufacturing defect** | 146 | 31% | Inspect fasteners/installation to separate defect from covered peril. |
| **Wear and tear / deterioration / age** | 117 | 24% | Freshness + directional/zone evidence to separate peril from aging. |
| **Insufficient wind** | 64 | 13% | NOAA gusts vs rated resistance + ASCE 7 zone pattern. |
| **Pre-existing / prior damage** | 38 | 8% | Pre-loss imagery; weathering assessment. |
| **Cosmetic only** | 26 | 5% | HAAG test squares + functional-damage criteria; check cosmetic-exclusion endorsement. |
| **No functional damage** | 12 | 3% | Mat-fracture / functional-damage documentation. |

(Grounds co-occur — many cases assert several. 340/478 cases had ≥1 detected ground.)

## Why this matters for the Copilot
These are the real arguments carriers make in litigation. Each maps to a **denial-to-action playbook** (`v0.5-copilot-intelligence/denial_to_action_framework.jsonl`): given an observed denial ground, the Copilot knows the factual questions, evidence checklist, technical investigation, possible responses, when the carrier may be right, and attorney-prep. The frequencies tell us which playbooks matter most (excluded-cause, maintenance, installation, wear-and-tear lead).

## Companion data (all 478 cases)
- `case_reasoning_records_auto.jsonl` — per-case de-identified reasoning sentences + detected grounds (478 records; 344 with reasoning sentences).
- `case_intelligence_records.jsonl` — per-case grounded synthesis: carrier position (**261** with a real extracted engineer/carrier conclusion, **217** an honest grounds-list fallback — **0 fabricated quotes, 0 residual contamination**), policyholder position, technical disagreement, evidence-gaps-to-fill, mapped playbooks, damage/material profile, next action, attorney flag. 341 cases map to ≥1 playbook; 262 attorney-flagged.
- `building_damage_image_index.csv` — **44,347 genuine damage photos** indexed by case/page/size.
- `damage_image_labels.jsonl` — photos caption-tagged by damage type + material (2,106 with explicit figure captions). Damage tags lead: impact 6,081 · fire 4,797 · water 4,436 · rot/decay 3,582 · wind 1,631 · settlement 1,628 · corrosion 1,192 · ponding 1,057 · hail 891. Material tags lead: wood framing 878 · tile 619 · siding 541 · metal 469 · drywall 326.
- `case_scope_terms.jsonl` — per-case estimate/repair line-item language (scope-pattern input).

## Honest limits
Auto-extracted (keyword/sentence), not expert-synthesized; a filed report is one party's evidence (not established fact); outcomes not in free docs; de-identified but verify before any external use; third-party reports copyrighted — internal reference/training exemplars only (never redistributed), counsel before scaling.
