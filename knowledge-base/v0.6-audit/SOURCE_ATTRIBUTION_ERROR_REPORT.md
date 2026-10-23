# Source-Attribution Error Report (Second-Pass Findings)

The reviewer showed that the "0/20 failure" claim was not credible because extracted "carrier/engineer conclusions" were frequently **not carrier conclusions at all** — they were policy wording, plaintiff allegations, lease text, court/regulatory text, or material from the wrong document entirely. This report documents each named case with the original passage, source, why the extraction was wrong, the corrected handling, and whether the case remains usable.

## Root flaw
The v1/v2 extractor selected sentences by **conclusion-shaped keywords** ("caused by", "no functional damage", "it is our opinion", "deterioration") with **no awareness of speaker or statement type**. It therefore labeled as "Carrier/engineer conclusion" any sentence containing those tokens, regardless of whether the speaker was the carrier's engineer, the policyholder, the policy form, a court, or an unrelated government report.

## The six named cases

### Case 234 — natural-resources text as water-damage evidence → **CONTAMINANT, REMOVED**
- **Extracted as carrier conclusion:** *"The national perspective was shifting from preoccupation with the extraction of natural resources to the more compelling problems of deterioration in natural systems of air, land, and water."*
- **Reality:** an **environmental/regulatory (EPA-type) document**; "water" matched "air, land, and water," "deterioration" matched a conclusion keyword. Mentions "State Plaintiffs," "hearings," "commenters."
- **Why wrong:** not an insurance claim; not a carrier statement; not about property damage.
- **Correction:** case removed from the dataset (quarantined, recoverable). `carrier_position = NOT_EXTRACTED`. **Not usable.**

### Case 167 — Reflecting-Pool granite coping in a plumbing scenario → **CONTAMINANT, REMOVED**
- **Extracted:** *"Deterioration of the joints at the Reflecting Pool granite coping… PROTECTION AND PRESERVATION OF CULTURAL RESOURCES … The NPS will endeavor…"*
- **Reality:** a **National Park Service cultural-landscape inventory** (National Mall Reflecting Pool). "Reflecting Pool," "concrete slab foundation," "differential soil settlement" matched water/structural keywords.
- **Why wrong:** a government preservation report, not a property-insurance claim or a carrier conclusion.
- **Correction:** removed (quarantined). **Not usable.**

### Case 14 — plaintiff cooperation language as a carrier/engineer conclusion → **MISATTRIBUTION, usable with corrected extraction**
- **Extracted as carrier conclusion:** *"At all times, Plaintiff made themselves and the Property available to, and fully cooperated with, the Defendant and its representative and agent to inspect and investigate the damages caused by the loss."*
- **Reality:** a **plaintiff allegation / complaint boilerplate** (cooperation averment). Other extracted sentences were **policy wording** ("The Policy covers property repairs… on a full replacement cost basis"; "pay Us the total billed minimum"; terrorism premium).
- **Why wrong:** speaker is the policyholder (or the policy form), not the carrier's engineer; no causation/ damage finding.
- **Correction:** these statements are reclassified `PLAINTIFF_ALLEGATION` / `POLICY_WORDING`; the case has **no genuine carrier conclusion → `carrier_position = NOT_EXTRACTED`**. Case is a real roof claim and stays, but is now `TEMPLATE_ONLY` (honest).

### Case 450 — policyholder's valuation allegation as a carrier conclusion → **MISATTRIBUTION, usable with corrected extraction**
- **Extracted as carrier conclusion:** *"The amount of damages determined by Defendant is inadequate to perform the repairs needed to fix all damages caused by the Loss and to restore Plaintiff's Property to its pre-Loss condition."*
- **Reality:** the **policyholder's allegation** that the carrier underpaid — the opposite of a carrier position. (This is a Hurricane Irma flood **underpayment** case.)
- **Why wrong:** speaker is the plaintiff; the sentence is the policyholder's position, not the carrier's.
- **Correction:** reclassified `PLAINTIFF_ALLEGATION`; it belongs in `policyholder_position`, not `carrier_position`. No carrier conclusion was extracted → `NOT_EXTRACTED`. Case stays (real flood claim), `TEMPLATE_ONLY`.

### Case 470 — plaintiff bad-faith/agent-duty allegation + roof terms in a fire scenario → **MISATTRIBUTION**
- **Extracted as carrier conclusion:** *"In the event the agent would have found that the Insured Property failed to qualify for coverage… (i.e. the roof is improperly described or affected by pre-existing conditions)…"* and *"Both Liberty and Axis thereby either knew or should have known of any material defect…"*
- **Reality:** **plaintiff allegations** about the agent's/carrier's duties in a bad-faith fire claim; "roof" is incidental to the agent-duty argument, not a roof finding.
- **Why wrong:** speaker is the plaintiff; statements are allegations ("knew or should have known"), not engineering conclusions; roof terminology is not a roof investigation.
- **Correction:** reclassified `PLAINTIFF_ALLEGATION`; `carrier_position = NOT_EXTRACTED`. Case is a real fire claim and stays; loss-type-gated recommendations now use fire steps (NFPA 921), not roof steps.

### Case 465 — lease-surrender language as a fire-related carrier conclusion → **already corrected**
- In the current build case465 is `TEMPLATE_ONLY` with no false conclusion. Lease/surrender language is now classified `POLICY_WORDING` (lease terms) and excluded from carrier conclusions.

## Pattern / taxonomy of the attribution errors
| Error class | Example cases | Corrected handling |
|---|---|---|
| Unrelated government/regulatory document | 234, 167 (+129, 488) | Removed as contaminant |
| Plaintiff allegation labeled as carrier conclusion | 14, 450, 470 | Reclassified `PLAINTIFF_ALLEGATION`; `NOT_EXTRACTED` |
| Policy/lease wording labeled as carrier conclusion | 14, 465 | Reclassified `POLICY_WORDING` |
| Damage-mechanism mismatch (roof terms in fire/water) | 470, 226 (prior) | Loss-type gating + `NOT_EXTRACTED` |

## Consequence for the metrics
Because many "extracted conclusions" were misattributed, the prior **"200 CASE_EXTRACTED"** count was **overstated**. The attribution-aware re-extraction (`cl_intelligence_v2.py`) recomputes this honestly — only genuine carrier/engineer conclusions count, and everything else becomes `NOT_EXTRACTED`. The corrected count is reported in the reconciled-metrics deliverable.
