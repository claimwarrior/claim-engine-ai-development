# Deliverable 4 — Professional Reports & Expert-Evidence Matrix

**Version:** v0.3 Phase 1 · **Date:** 2026-10-16
**Purpose:** the structured decision framework for *which* reports/investigations/certifications a loss needs, *when*, from *whom*, and what Claim Engine should do when one is **missing** or **contradictory**. Integrates into every loss playbook (the per-playbook "Professional Reports & Evidence" section references this matrix).

> **Core discipline (directive §10):** a report can be **helpful without being legally required.** Never present a report as universally mandatory unless supported by applicable law, policy, or a governing authority. **A missing report is not automatically a claim deficiency** — first search authorized existing claim documents, emails, comments, and prior inspection sessions; avoid duplicate requests.

---

## 1. Requirement tiers
`REQ-LAW` legally/contractually required · `REQ-AUTH` required by an authority/permitting process · `REC` strongly recommended · `COND` conditionally useful · `OPT` generally optional/unnecessary. **All tiers are VERIFY against the actual policy + jurisdiction.**

## 2. Report-intelligence lifecycle statuses (proposed model — not existing CRM functionality)
`Not Evaluated → Report Potentially Relevant → Existing Report Located → Report Requested → Awaiting Report → Report Received → Under Professional Review → Additional Investigation Recommended → Evidence Sufficient → Not Applicable → Waived With Reason`

---

## 3. The matrix

| Report | Triggering scenario | Tier | Issuing authority / qualified preparer | Timing / preservation | Typical findings | Limitations | If MISSING, AI should… |
|---|---|---|---|---|---|---|---|
| **Police report** | theft, burglary, vandalism, malicious mischief, vehicle impact, civil disturbance, suspicious incident | REQ-LAW/contract common for theft (notice + report number often a policy condition — **VERIFY**) | law enforcement | file promptly (report # needed); preserve scene/footage | incident record, report #, witness info | fact of report ≠ proof of loss amount; may omit value | check for an existing report/number; if truly none, flag whether the incident was reported and whether a report is obtainable — **not** auto-deny |
| **Fire department incident report** | any fire | REC (nearly always locate it) | fire department | post-incident; request early | response, suppression, basic cause note | routine run report ≠ formal O&C | locate the official incident record (a fire estimate with none is a gap) |
| **Fire marshal report** | suspected arson, complex/large fire, fatality | COND (not automatic for every fire) | fire marshal | investigation-dependent | official cause determination | may be "undetermined"; not every fire triggers one | determine whether a marshal investigation occurred; don't assume it did |
| **Independent fire origin-&-cause (NFPA 921)** | disputed/excluded cause, suspicious origin, electrical/mechanical ignition, major loss, subrogation | REC where contested | **IAAI-CFI / NAFI-CFEI** | **before scene alteration** (spoliation) | scientific-method cause classification | opinion, not fact; Daubert exposure | if carrier attributes an **excluded** cause with no substantiated O&C, recommend reviewing findings + considering qualified independent investigation |
| **Plumbing report** | pipe rupture, hidden leak, failed fitting, drain/sewer failure, sudden-vs-long-term dispute | REC (causation) | **licensed plumber** | **preserve the failed component** | failure mechanism, location | distinguish *observation* (what failed) from *conclusion* (how long / coverage) | if sudden-vs-seepage is disputed with no plumber findings/failed-component docs, obtain available records + preserve the part |
| **Structural / forensic engineering** | collapse, foundation movement, fire-weakened structure, impact, roof-causation dispute, **demolition recommendation** | REC; REQ-AUTH where a PE stamp is required for permit | **licensed PE/SE** (geotech where soils) | before demolition; document concealed conditions | residual capacity, causation, repair-vs-replace | **AI/PA cannot certify**; Daubert | if a contractor recommends demolition with no engineering review, recommend qualified structural review **before** relying on it |
| **Roofing consultant / infrared survey** | roof causation dispute, low-slope/commercial, hidden moisture | COND/REC | roofing consultant; IR thermographer | post-loss | membrane condition, moisture map, wind/hail assessment | consultant ≠ engineer for structure | recommend when roof scope/causation is contested, esp. low-slope |
| **Electrician report** | surge/lightning, electrical fire, panel/switchgear damage | COND/REC | **licensed electrician** | post-loss | damage/causation to electrical | surge proof is contested | recommend for electrical-damage/surge disputes |
| **HVAC report** | smoke contamination, equipment damage, mechanical failure | COND/REC | HVAC tech / engineer | post-loss | contamination, functionality | — | recommend for HVAC-contamination or equipment disputes |
| **Industrial hygiene / mold assessment** | smoke/soot migration, mold, air quality, contamination | REC; REQ-AUTH where state licensing (TX/FL/NY/CA mold) | **CIH / licensed mold assessor** (separate from remediator) | before + after (clearance) | Condition/contamination, clearance | no numeric action levels for mold/soot | recommend for migration/odor disputes and before broad replacement |
| **Water mitigation logs / moisture mapping / psychrometric** | any water loss | REC (equipment-day billing fails without them) | restoration contractor | **contemporaneous** | drying progress to dry standard | not causation | flag equipment-day billing with no dry logs |
| **Laboratory analysis / material ID / manufacturer repairability** | soot/mold speciation, discontinued materials, matching | COND | accredited lab; manufacturer | as needed | speciation, discontinuation, LKQ | paywalled standards | recommend ITEL/manufacturer letter for matching/discontinuation |
| **Building inspector / code report** | permit, code trigger, re-roof, structural | REQ-AUTH at permit | building department (AHJ) | at permit/inspection | adopted edition + required items | edition-/amendment-specific | obtain the AHJ written code-cited determination for O&L |
| **Condemnation / demolition order** | constructive total loss, unsafe structure | REQ-AUTH | building official | pivotal for total-loss/ALE | unsafe/condemned determination | — | locate for constructive-total-loss and ALE support |
| **Floodplain-administrator / FEMA substantial-damage** | floodplain repair ≥ threshold | REQ-AUTH | floodplain administrator | at permit | 50%-rule determination | local threshold varies | obtain for O&L/flood interplay |
| **Arborist report** | tree damage/removal, root-related | COND | certified arborist | post-loss | tree condition, removal need | — | recommend for tree-removal/root disputes |
| **Pool contractor report** | pool/spa damage | COND | pool contractor | post-loss | shell/equipment damage | — | recommend for pool claims |
| **Geotechnical report** | settlement/heave, retaining-wall, soils | REC for earth-movement disputes | geotechnical engineer | borings/soil tests | soil behavior, cause | — | recommend for foundation/earth-movement disputes |
| **Environmental assessment** | asbestos, lead, chemical, biohazard | REQ-AUTH where regulated | licensed environmental pro | before disturbance | hazard survey, clearance | regulated handling | recommend before demo where age/use suggests hazards |
| **Forensic accounting** | business interruption, large contents, financial-motive rebuttal | REC for BI | **CPA/CFF forensic accountant** | engage early | period-of-restoration, lost income | separate economic loss from policy amount | recommend when BI demands lack accounting support |
| **Equipment failure analysis / machinery inspection** | equipment breakdown, machinery, refrigeration | COND/REC | manufacturer / forensic engineer | before repair/replace | failure cause, salvage | — | recommend for equipment-breakdown disputes |

---

## 4. Report quality & contradiction analysis
Evaluate every report on: **author qualifications · scope of assignment · inspection date · observations · testing methodology · evidence reviewed · applicable standards · alternative explanations · assumptions · limitations · unsupported conclusions · conflicting findings · missing supporting data.**
- **Distinguish observations (fact) from opinions (causation/scope).**
- The AI **may** identify apparent gaps or contradictions but **must not** automatically declare an expert report invalid.
- **Contradictory reports:** surface both, identify the specific point of disagreement, note which is better-supported by its own data (e.g., carrier engineer's conclusion not supported by its field notes — the Sandy pattern), and route to the appropriate specialist/counsel. **Attack the analysis before imputing bias.**

## 5. Evidence preservation & urgency
Preserve before destructive work: **fire scene, failed plumbing components, damaged electrical equipment, roof material samples, structural components, damaged machinery, security footage, witness information, testing samples, demolition documentation** — with **chain of custody** and attention to **spoliation**. **Never delay urgent life-safety measures to preserve evidence.** Flag when immediate professional/legal attention may be appropriate before evidence is altered.

## 6. Proactive missing-report detection (examples — recommend, don't assert)
- Theft claim, no police report/number → check whether reported + obtainable.
- Fire estimate, no incident report → locate the official record.
- Carrier attributes an excluded fire cause, no substantiated O&C → review findings + consider independent O&C.
- Sudden-vs-long-term water dispute, no plumber/failed-component docs → obtain records + preserve the part.
- Demolition recommended, no engineering report → qualified structural review first.
- ALE duration questioned, no reconstruction schedule → obtain the schedule + review period-of-restoration.
- BI demand, insufficient accounting records → identify missing financials + forensic-accounting review.

**Every recommendation states *why* the report matters and *what claim issue* it helps resolve — and remains subject to employee approval and permissions.**
