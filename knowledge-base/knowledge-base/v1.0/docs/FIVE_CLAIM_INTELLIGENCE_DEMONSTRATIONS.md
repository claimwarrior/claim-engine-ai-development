# Five Claim-Intelligence Demonstrations

*Produced by running the actual local retrieval prototype (`code/retrieve.py`) over the 359-record knowledge base. SOURCE-CONFIRMED evidence (attributed carrier conclusions with file+page, estimate scope, documented outcomes) is kept separate from RESEARCHER-DERIVED guidance (the loss-type x denial-ground framework + national standards). Where historical support is thin, it says so. No fabricated cases or citations.*

## Scenario 1 - Water
**Claim problem:** A carrier denies a pipe leak claim citing long-term seepage and deterioration.

**1. Query to the knowledge base:** `pipe leak long-term seepage deterioration denial sudden accidental discharge` (filters: loss_type=water_plumbing)

**2-4. Retrieved intelligence records / historical cases / source citations:**
- **CE-INTEL-CASE443** (case443, GA, quality 6, rel 0.31) — carrier conclusion: _"We" pay the amount determined in c._ — cites: exhibit1.pdf p43, exhibit1.pdf p44 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE447** (case447, TN, quality 6, rel 0.29) — carrier conclusion: _No other damage that was attributed to the water leak were observed._ — cites: exhibit2.pdf p2, exhibit2.pdf p5 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE455** (case455, OK, quality 6, rel 0.28) — carrier conclusion: _Dirt, grease, and significant tree roots were observed occluding the line and restricting flow._ — cites: exhibit1.pdf p14, exhibit1.pdf p17 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE200** (case200, DC, quality 5, rel 0.30) — carrier conclusion: _The engineering analysis determined that corrosion is not limited to discrete roof leaks._ — cites: exhibit1.pdf p30, exhibit1.pdf p32 — outcome: PENDING/UNRESOLVED

**5. What the AI can conclude:** At least one retrieved case has a SOURCE-CONFIRMED carrier/engineer conclusion on this loss type; the loss-appropriate investigation set and playbook apply.
**6. What the AI cannot conclude:** it cannot state the active claim's outcome, the carrier's exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.
**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** appliance/plumbing maintenance records; code-compliant connection; ensuing-loss exception; exact water exclusion (seepage, sewer backup); flood vs water-damage; gradual seepage (often excluded) vs sudden discharge (covered)
**8. Recommended next actions:** CHALLENGE SUPPORTABLE — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.
**9. Questions for engineer / estimator / attorney:** Did the carrier's expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state's law governs the asserted ground(s)? (VERIFY)
**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.

## Scenario 2 - Roof
**Claim problem:** A carrier attributes roof damage to wear and tear rather than hail.

**1. Query to the knowledge base:** `roof hail damage vs wear and tear aging functional damage denial` (filters: loss_type=roof_wind_hail, ground=wear_and_tear)

**2-4. Retrieved intelligence records / historical cases / source citations:**
- **CE-INTEL-CASE108** (case108, TX, quality 7, rel 0.24) — carrier conclusion: _Kaemmerling reviewed weather data and concluded that the January 2022 storm was the only storm capable of causing the damage to Plaintiff’s roof._ — cites: exhibit1.pdf p3 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE01** (case01, TX, quality 6, rel 0.27) — carrier conclusion: _ No Functional Hail Damage: While cosmetic indentations from historical hailfall were observed on HVAC condenser fins, there was no functional hail d_ — cites: exhibit1.pdf p7, exhibit1.pdf p8 — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE73** (case73, TX, quality 7, rel 0.23) — carrier conclusion: _Our investigation found widespread evidence of traumatic impact consistent with hail and/or windblown projectiles on or around the date of loss._ — cites: exhibit1.pdf p5, exhibit1.pdf p10 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE97** (case97, CO, quality 7, rel 0.23) — carrier conclusion: _Underwriting or Coverage Concerns: Our inspection revealed no underwriting concerns._ — cites: exhibit3.pdf p2, exhibit3.pdf p2 — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE

**5. What the AI can conclude:** At least one retrieved case has a SOURCE-CONFIRMED carrier/engineer conclusion on this loss type; the loss-appropriate investigation set and playbook apply.
**6. What the AI cannot conclude:** it cannot state the active claim's outcome, the carrier's exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.
**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** ASCE 7 directional/zone mapping; ASCE 7 zone pattern; HAAG functional test squares per slope; NOAA hail size vs shingle rating; NOAA qualifying-event record; NOAA/METAR peak gusts
**8. Recommended next actions:** CHALLENGE SUPPORTABLE — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.
**9. Questions for engineer / estimator / attorney:** Did the carrier's expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state's law governs the asserted ground(s)? (VERIFY)
**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.

## Scenario 3 - Fire
**Claim problem:** A carrier pays visible fire damage but disputes smoke contamination in adjacent rooms.

**1. Query to the knowledge base:** `fire smoke soot contamination adjacent rooms HVAC dispute` (filters: loss_type=fire_smoke)

**2-4. Retrieved intelligence records / historical cases / source citations:**
- **CE-INTEL-CASE466** (case466, TN, quality 2, rel 0.22) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE145** (case145, MO, quality 2, rel 0.21) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE191** (case191, VA, quality 2, rel 0.20) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE23** (case23, FL, quality 2, rel 0.15) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE

**5. What the AI can conclude:** Only loss-appropriate investigation guidance and comparable-case patterns — NO source-confirmed carrier conclusion was retrieved for this exact problem.
**6. What the AI cannot conclude:** it cannot state the active claim's outcome, the carrier's exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.
**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** HVAC/contents contamination; NEC code-compliant wiring; NFPA 921 origin-&-cause; Ordinance & Law (code-upgrade); arson/intentional exclusion; code-violation check
**8. Recommended next actions:** CHALLENGE SUPPORTABLE — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.
**9. Questions for engineer / estimator / attorney:** Did the carrier's expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state's law governs the asserted ground(s)? (VERIFY)
**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.

## Scenario 4 - Structural
**Claim problem:** A carrier denies foundation/framing damage based on pre-existing settlement.

**1. Query to the knowledge base:** `foundation framing damage pre-existing settlement structural movement` (filters: loss_type=structural_foundation)

**2-4. Retrieved intelligence records / historical cases / source citations:**
- **CE-INTEL-CASE244** (case244, NY, quality 3, rel 0.54) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE232** (case232, MA, quality 1, rel 0.57) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE326** (case326, TN, quality 1, rel 0.57) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE53** (case53, MO, quality 1, rel 0.57) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED

**5. What the AI can conclude:** Only loss-appropriate investigation guidance and comparable-case patterns — NO source-confirmed carrier conclusion was retrieved for this exact problem.
**6. What the AI cannot conclude:** it cannot state the active claim's outcome, the carrier's exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.
**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** independent inspection + scope documentation
**8. Recommended next actions:** INSUFFICIENT EVIDENCE — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.
**9. Questions for engineer / estimator / attorney:** Did the carrier's expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state's law governs the asserted ground(s)? (VERIFY)
**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.

## Scenario 5 - Commercial
**Claim problem:** A carrier disputes business interruption and restoration scope after a covered loss.

**1. Query to the knowledge base:** `commercial business interruption period of restoration scope dispute income` (filters: loss_type=commercial_bi)

**2-4. Retrieved intelligence records / historical cases / source citations:**
- **CE-INTEL-CASE362** (case362, WA, quality 2, rel 0.36) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE298** (case298, TX, quality 2, rel 0.36) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: SETTLED_OR_DISMISSED_W_PREJUDICE
- **CE-INTEL-CASE153** (case153, KS, quality 2, rel 0.36) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED
- **CE-INTEL-CASE55** (case55, RI, quality 2, rel 0.34) — carrier conclusion: _NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)_ — cites: n/a — outcome: PENDING/UNRESOLVED

**5. What the AI can conclude:** Only loss-appropriate investigation guidance and comparable-case patterns — NO source-confirmed carrier conclusion was retrieved for this exact problem.
**6. What the AI cannot conclude:** it cannot state the active claim's outcome, the carrier's exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.
**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** business-income loss calc; civil-authority/dependent-property; extra-expense docs; period-of-restoration; pre-loss operating records; proof-of-loss adequacy
**8. Recommended next actions:** CHALLENGE SUPPORTABLE — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.
**9. Questions for engineer / estimator / attorney:** Did the carrier's expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state's law governs the asserted ground(s)? (VERIFY)
**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.
