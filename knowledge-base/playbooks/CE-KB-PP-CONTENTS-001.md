# CE-KB-PP-CONTENTS-001 — Personal Property / Contents: Valuation, Sublimits, Restoration vs. Replacement

| | |
|---|---|
| **Playbook ID** | CE-KB-PP-CONTENTS-001 |
| **Version** | 0.2.0 |
| **Review status** | **Source-Verified** (awaiting expert review — NOT Validated) |
| **Last verification** | 2026-10-16 |
| **Primary discipline** | Public adjuster · with contents-restoration, forensic/IH, forensic-accounting (commercial) input |
| **Loss types** | Any peril damaging personal property — Coverage C (residential) / Business Personal Property (commercial) |
| **Components** | Furniture, electronics, appliances, clothing, textiles, high-value items; commercial stock, machinery, tenant improvements |
| **Claim stages** | Inventory → restoration triage → ACV/RCV settlement → recoverable depreciation release |
| **Orientation** | **Pro-policyholder.** Goal: secure the full justifiable contents recovery — correct valuation, scheduled high-value items at full value, non-restorable items replaced (not clean-only), and the **recoverable-depreciation holdback** — and get it **approved**. Honest where the carrier is right to restore (not replace) or cap at a sublimit. |

> **Scope boundary (per master directive).** Contents evaluation is a **separate workflow** from the building-damage AI Inspection image-analysis; this playbook does **not** expand building image-analysis into contents assessment. **Honest-status banner:** Source-Verified, **not Validated**. All sublimit figures are **typical/illustrative — VERIFY against the policy + ISO edition**. Case holdings secondary-sourced — **KeyCite before any filing**. VERIFY-by-state; ADVISORY.

---

## A. Professional Understanding

**Coverage C is named-perils (HO-3).** The HO-3 is a **split form:** open-perils for the structure (A/B), **named-perils for contents (C)**. The **HO-5** upgrades Coverage C to open-perils. (Exact peril enumeration is edition-dependent — VERIFY.)

**ACV vs. RCV + the recoverable-depreciation holdback.** Base Coverage C settles at **ACV** unless a replacement-cost endorsement (**ISO HO 04 90**, "Personal Property Replacement Cost Loss Settlement") is attached. The **"replace-to-recover" mechanic:** the carrier inventories each item (age/condition/replacement cost), applies depreciation, **pays ACV first**, and **withholds the depreciation as recoverable depreciation**, released **only after the insured actually replaces the item and submits proof** (receipts). A **deadline** to complete replacement is common (study guides cite ~180 days or "per policy" — illustrative, VERIFY). Under a **pure-ACV** policy the first check is final. (HO 04 90 typically excludes fine arts/collectibles/antiques and items not in good/workable condition.)

**Special limits (sublimits) — internal per-category caps inside Coverage C (they do NOT add to it). Typical/illustrative (VERIFY per policy/edition):**
| Category | Typical cap | Trigger |
|---|---|---|
| Money, bank notes, coins, bullion | **$200** | all loss |
| Securities, deeds, manuscripts, tickets, stamps | **$1,500** | all loss |
| Watercraft / trailers | **$1,500** | all loss |
| Jewelry, watches, furs, precious stones | **$1,500** | **theft only** |
| Firearms & related | **$2,500** | **theft only** |
| Silverware/goldware/pewterware | **$2,500** | **theft only** |
| Business property on premises | **$2,500** | all loss |

**Critical correct-application points:** the jewelry/firearm/silverware caps bite **only on theft** — a ring destroyed by **fire** is paid to the **full Coverage C limit**, not capped at $1,500. Caps are **aggregate per category**, not per item (two stolen $3,000 watches = $1,500 total, not $1,500 each).

**Scheduling (HO 04 61 / Personal Articles Floater).** Lists each item at a **stated value**, overriding the sublimit: pays the stated value, converts to **open-peril/all-risk** (including **mysterious disappearance**, which the base HO generally does **not** cover), and **removes the deductible** for scheduled items. Typically requires a **recent appraisal/bill of sale**; settlement is usually **agreed/stated value** (VERIFY — some stand-alone forms settle repair-or-replace). Carriers often won't schedule single pieces above ~$10k–$20k on an HO endorsement (specialty market).

**Residential vs. commercial.** Commercial = **Business Personal Property (CP 00 10 Coverage B)** — furniture/fixtures/machinery/**stock** (raw/in-process/finished) + **tenant improvements & betterments** + personal property of others; default **ACV**; **stock** at ACV unless a **selling-price** endorsement (Manufacturer's Selling Price, finished stock only — form # commonly cited CP 99 30, **UNVERIFIED**) covers the lost profit margin; **TI&B** valued by a three-part rule (repaired → standard valuation; not repaired but still used → prorated **"use interest"**; not repaired + landlord pays → tenant paid nothing). RC is owed only if the **RC option was elected** and the property is **actually repaired/replaced** (the **"180-day"** CP provision is the window to notify intent to claim RC, **not** a deadline to finish repairs).

**Common misunderstandings.** "All contents are RCV" (default is **ACV** unless endorsed); "the sublimit applies to any loss" (several apply **only to theft**); "mysterious disappearance is covered" (generally **only** if scheduled); "stock is paid at retail" (only with a selling-price endorsement).

**When the carrier is RIGHT (don't push — it won't get approved).** Stock at ACV without a selling-price endorsement; TI&B **use-interest** proration when the tenant doesn't repair but keeps using the space; **no payment** to a tenant whose landlord actually pays to repair TI&B; recovery limited to ACV until the item is **actually replaced**; a sublimit **correctly** applied to an unscheduled theft of a capped category; an item that is genuinely **restorable, not replaceable** (§G).

Sources: [UP, Depreciation Basics](https://uphelp.org/claim-guidance-publications/depreciation-basics/) · [Hunton, *Lammert* (TN)](https://www.hunton.com/hunton-insurance-recovery-blog/tennessee-high-court-excludes-labor-costs-from-insurers-actual-cash-value-depreciation-calculations) · [IRMI, selling-price clause](https://www.irmi.com/term/insurance-definitions/selling-price-clause-or-endorsement) · [IRMI, improvements & betterments](https://irmi.com/term/insurance-definitions/improvements-and-betterments) · [Verisk XactContents methodology](https://files.helpdocs.io/pxEGJf5YY0/other/[REDACTED-NUM]/2146-whitepaper-xact-contents-pricing-methodology.pdf).

---

## B. Proactive Detection Triggers

1. **Contents paid at ACV with no RCV follow-up [D]** (RCV policy) → recoverable-depreciation recovery.
2. **Sublimit items under-scheduled [D]** (high-value jewelry/firearms/collectibles unscheduled) → scheduling/coverage-gap flag.
3. **No sworn inventory built [D]** → the duty-after-loss inventory is the foundation; absence blocks recovery.
4. **Non-restorable items being cleaned not replaced [AI]** → clean-vs-replace dispute (§G).
5. **Excessive/blanket depreciation [AI]** (one flat % across all property; implausible useful lives) → depreciation challenge.
6. **Commercial stock valued at cost with no selling-price endorsement check [D]**; **TI&B** valuation applied without confirming repair status.

**False positives:** correctly-applied theft sublimits on unscheduled property; genuinely restorable surface-contaminated items; stock legitimately at ACV absent an endorsement. Don't auto-flag a sublimit as an error.

---

## C. Senior Specialist Investigation Methodology

1. **Build the room-by-room sworn inventory** — per the duties-after-loss condition: **quantity, description, age, replacement cost, and amount of loss**, with **supporting documents** (receipts, proofs of payment). Practical grid: item · qty · description · **brand/serial/model** · place of purchase · age · condition · replacement cost · sales tax · total · dep% · dep$ · **ACV**. "When in doubt, leave it out"; have an independent reviewer check duplicates.
2. **Source pricing** — **LKQ (like, kind, and quality)** current-equivalent via valuation databases (XactContents vendor-specific/general-quote "good/better/best"; Enservio TrueLKQ) with built-in life-expectancy for ACV; shipping often **not** included (add it). For discontinued items, the database scores **critical attributes** to suggest a current LKQ match.
3. **Document proof of ownership** — receipts, **bank/credit-card statements**, photos/video (old phone/cloud photos prove ownership **and** condition/age), declarations, warranty cards, manuals, affidavits. **Never guess** a date/value — a wrong "fact" becomes a **material misrepresentation**; the honest answer is "I don't know." *(US case law on a "preponderance" proof-of-ownership standard was not verified — VERIFY state law; foreign ombudsman "balance of probabilities" material is NOT US authority.)*
4. **Clean-vs-replace triage** — sort each item **salvageable / questionable (test-clean) / non-salvageable** weighing soot/contamination, odor, structural integrity, and **restoration cost vs. replacement cost** (§G).
5. **Non-restorable opinions** — material-by-material, evidence-backed (porosity, embedded odor, Category 3 water, corrosion, heat).
6. **The two phases (mitigation vs. indemnity)** — see below.
7. **Experts/vendors:** contents-restoration specialist, contents-inventory company, forensic/IH (contamination), forensic accountant (commercial stock/BPP).

---

## Professional Reports & Evidence
**Likely relevant:** the **sworn personal-property inventory** + supporting receipts/records (the core proof); **contents-restoration** inventory + salvageability report; **appraisals** for scheduled/high-value items; **police report** for theft (a theft claim with no report/number is a gap); **CIH** for contamination-driven non-restorable opinions; **forensic-accounting / stock-valuation** report (commercial). **Evaluate quality:** does the inventory carry the required fields + documents; are non-restorable calls evidence-backed; is depreciation itemized/measurable (e.g., CA §2695.9(f)). Distinguish **observations** (what's damaged) from **opinions** (restorable vs. not; value). **Preserve:** damaged items (or photo-document) before disposal; retain non-restorable items the carrier may take as **salvage**.

---

## D. Evidence Requirements

| Tier | Evidence |
|---|---|
| **Minimum** | Loss narrative; declarations (Coverage C limit, sublimits, HO 04 90/04 61 endorsements, ACV/RCV); initial damaged-item list. |
| **Preliminary** | Room-by-room inventory with core fields; photos; proof-of-ownership proxies; restoration triage. |
| **Supported demand** | Sworn inventory with age/condition/RCV/ACV + supporting documents; LKQ pricing; non-restorable salvageability opinions; scheduled-item appraisals; (commercial) stock/BPP/TI&B valuation. |
| **Requires professional verification** | Contents-restoration salvageability report; CIH for contamination; appraisal for high-value/scheduled; forensic accounting for commercial stock. |
| **Missing evidence that blocks a conclusion** | No inventory/supporting documents (can't carry the duty-after-loss burden); no proof the item was actually replaced (RCV holdback not yet owed); guessed/fabricated facts (misrepresentation risk). |

---

## E. Carrier Position & Dispute Analysis (two-sided)

| Carrier position | Evidence FOR carrier | Policyholder rebuttal | When carrier is RIGHT |
|---|---|---|---|
| **Excessive depreciation** | Age; useful-life tables | Depreciation is **subjective/negotiable**; condition > age; antiques/fine art/jewelry shouldn't depreciate; demand itemized/measurable (CA §2695.9(f)); labor-depreciation split (*Lammert*/*Adams*) | Legitimate age/condition depreciation, itemized |
| **No proof of ownership** | No receipts; unexplained inventory | Reconstruct with bank/credit records, photos, affidavits; receipts not strictly required | Insured can't substantiate existence/ownership |
| **Mysterious disappearance** | Unexplained loss, no theft evidence; base HO excludes | Scheduled items (HO 04 61) cover it; insurer bears the burden on all-risk scheduled | Unscheduled property + no theft shown (and a mysterious-disappearance exclusion) |
| **Sublimit cap** | Unscheduled capped category | Scheduling; theft-only caps don't apply to non-theft perils (fire); aggregate vs. per-item | Correctly capped unscheduled theft of a capped category |
| **Restorable, not replace** | Surface contamination; cost-to-clean ≪ replace; restorer's salvage call | Porous + embedded odor/Condition 3/Category 3; failed test-clean; restoration ≈/> replacement | Competent restorer returns item to pre-loss condition |
| **Material misrepresentation / inflated claim** | Knowing, material false statement (*Cummings*; concealment/fraud clause) | Innocent/immaterial error; no intent; some states require materiality **+ reliance** | Deliberate, material falsity / inflation proven |

---

## F. Policy, Legal & Regulatory Analysis (VERIFY-by-state; ADVISORY)

- **Duties after loss** — prepare an **inventory of damaged personal property** (quantity, description, ACV, amount of loss) with **bills/receipts attached**; **sworn proof of loss within 60 days of the insurer's written request** (clock runs from the request, not the loss); EUO; protect from further damage.
- **ACV definitions (three competing methods — VERIFY):** replacement cost **less depreciation** (traditional default when undefined); **fair market value** (e.g., CA; FL treats ACV ≈ FMV, courts split); **broad evidence rule** (fact-finder weighs all evidence — **majority**, incl. NY/NJ; **PA does not** follow it).
- **Labor-depreciation split (affects ACV; mostly structure case law — contents largely untested):** **prohibit** depreciating labor — Arkansas *Adams v. Cameron Mutual*, 2013 Ark. 475 (**superseded for losses on/after Aug 1, 2017** by **Ark. Code §23-88-106(a)(2)**); Tennessee *Lammert v. Auto-Owners*, No. M2017-2546-SC-R23-CV (Tenn. 2019) (ambiguous ACV → labor not depreciated). **Allow** — Oklahoma *Redcorn v. State Farm*, 55 P.3d 1017 (Okla. 2002). **VERIFY-by-state and by property type** (don't assume a structure holding controls contents). *(Secondary-sourced — KeyCite.)*
- **Concealment/Fraud clause** — voids coverage for **intentional** concealment/misrepresentation of a **material** fact; summary-judgment standard (*Cummings v. Fire Ins. Exch.*, 202 Cal. App. 3d 1407 (1988)): (1) material matter, (2) knowingly/willfully false, (3) intent to deceive. Some states (WI/NE/MT) statutorily require **materiality + reliance/intent**; SC limits forfeiture to the misrepresented part. *(Secondary-sourced — KeyCite.)*
- **Mysterious disappearance** — vague term; at most *circumstantial evidence of theft* (*Lovas v. St. Paul*, 240 N.W.2d 53 (N.D. 1976)); under all-risk **scheduled** coverage the insurer bears the burden of proving an exclusion.
- **Matching (contents sets/suites, by analogy to building-material matching)** — state-split; see [CE-KB-PA-MATCH-001](CE-KB-PA-MATCH-001.md).
- **Commercial:** CP 00 10 BPP; stock ACV vs. **selling-price endorsement**; **TI&B three-part valuation**; RC owed only if elected + actually replaced.

**Attorney-review flags:** ACV definition + labor-depreciation rule in the loss state; concealment/fraud exposure; mysterious-disappearance; scheduled-item disputes; commercial stock/TI&B valuation.

---

## G. Technical & Construction Analysis — Contents restoration standards

- **Triage model:** salvageable / questionable (**test-clean** a sample before committing) / non-salvageable, weighing contamination, odor, integrity, and **cost-to-restore vs. replace**.
- **Economic restorability test:** restorable when restoration costs **less** than LKQ replacement; non-restorable when restoration **approaches/exceeds** replacement value. *(Directional vendor ratios: ~10–20% of replacement for high-value textiles; ~⅓ for electronics — UNVERIFIED.)*
- **Technical restorability by contaminant:** **water** — Category drives fate (Cat 1 broadly restorable; **Cat 3** pushes porous contents to disposal); **smoke/soot** — surface soot on non-porous = cleanable, **embedded** soot/odor in porous = non-restorable; **mold** — Condition 3 growth in porous = removed/discarded, non-porous/sound semi-porous = cleanable.
- **Electronics:** soot is **acidic + conductive** → corrosion/shorts; **do not power on**; remove batteries; recover data; clean/test; non-restorable when heat-warped or batteries swollen. (**Data may be recoverable even when the device is a total loss.**)
- **Standards:** IICRC **S500** (water — includes contents evaluation), **S520** (mold — contents remediation + clearance), **S540** (trauma/biohazard — contents + regulated waste), **S700-2025** (fire/smoke — contents restoration section); **S740** (fire/smoke **personal items**) is **in development / not yet published**. EPA: porous/absorbent materials may have to be **discarded**; ~10 sq ft DIY-vs-professional mold threshold. *(Internal technical criteria are paywalled — summarized.)*

---

## The two phases of a contents claim — SEPARATE THEM

### Phase 1 — MITIGATION / Restoration (service)
- **Scope:** emergency **pack-out**, cleaning/deodorization/ozone, electronics restoration, **storage**, pack-back.
- **Pricing basis:** billed as a **service** (labor/time + equipment + cleaning materials + transport + storage), often a **separate restoration invoice**.
- **Depreciation:** as a **service**, carries **little or no depreciation** (you're paying to clean, not buying a used item — practitioner convention; **UNVERIFIED** against a primary source; VERIFY).
- **Vendor:** contents-restoration specialist / inventory company.
- **Distinct disputes:** clean-vs-replace, extent of cleaning, test-clean results, pack-out/storage duration, improper depreciation of restoration labor.

### Phase 2 — INDEMNITY / Replacement
- **Scope:** **non-restorable items** settled on the personal-property side, valued **like, kind, and quality**, subject to **ACV/RCV**, **depreciation**, and **category sublimits**.
- **Pricing basis:** LKQ replacement pricing (XactContents/Enservio); recoverable-depreciation holdback released on **actual replacement** + receipts.
- **Distinct disputes:** valuation/pricing, depreciation amount/recoverability, sublimit caps, proof of ownership, scheduled-item value.

> **Leverage:** restoration is often cheaper than replacement **and** avoids depreciation disputes, which is why adjusters favor it — so ensure restoration is **warrantied to pre-loss condition** and that **no depreciation is wrongly applied to restoration labor.**

---

## H. Find the Money (POTENTIAL — not owed until proven & approved)

1. **Recoverable depreciation** — the RCV−ACV holdback released after **actual replacement** + receipts (frequently never collected).
2. **Non-restorable replacement** (not a clean-only allowance) — where porous/embedded/Cat-3/corroded/heat-damaged.
3. **Scheduled high-value items at full stated value** — jewelry/art/collectibles via HO 04 61, bypassing sublimits + deductible, incl. mysterious disappearance.
4. **Pack-out / cleaning / storage** billed as a **service** with little/no depreciation.
5. **Sublimit correction** — theft-only caps not applied to non-theft perils; aggregate-vs-per-item; scheduling gaps.
6. **Commercial:** stock at **selling price** (where endorsed); **TI&B** at the correct valuation; **BPP** RCV where elected + replaced.
7. **Loss-of-use / BI interplay** where contents loss impairs habitability/operations.

**Overlap cautions:** don't double-count an item as both restored (Phase 1) and replaced (Phase 2); keep the restoration invoice (service) and the replacement indemnity (ACV/RCV) on distinct ledgers so totals reconcile and depreciation isn't misapplied.

**Worked example (hypothetical).** Smoke loss. Phase 1: pack-out + cleaning + storage of salvageable contents = **$14,000** service invoice, little/no depreciation. Phase 2: 40 non-restorable porous items (upholstery, mattresses) replaced LKQ, **RCV $22,000 → ACV $14,500**, recoverable depreciation **$7,500** released on replacement; one scheduled $9,000 ring paid in full (not capped at $1,500). *Illustrative only.*

---

## I. Next-Best-Action Intelligence

| Action | Trigger | Reason | Evidence | Priority | Role | Expected result | Approval | CRM mapping |
|---|---|---|---|---|---|---|---|---|
| Build the sworn room-by-room inventory | Any contents loss | Foundation for all recovery | inventory | High | PA/inventory co. | Supported claim | none | contents task |
| Flag recoverable depreciation after replacement | RCV policy, ACV paid | Collect the holdback | receipts | High | PA | Final contents payment | adjuster | closing task |
| Check for scheduling of high-value items | Jewelry/firearms/art present | Bypass sublimits | declarations | High | PA | Full-value recovery | none | doc-request task |
| Obtain restorer salvageability opinions | Clean-vs-replace dispute | Support non-restorable replacement | restoration | Medium | Restoration | Replacement justification | none | restoration task |
| Separate restoration invoice from replacement indemnity | Both phases | Prevent misapplied depreciation | both | High | PA | Clean reconciliation | none | invoice tasks |
| Confirm stock/TI&B valuation (commercial) | Commercial BPP | Selling-price + use-interest | financials | Medium | PA/accountant | Correct valuation | none | BPP task |

Maps to the existing Assembly Line workflow — no parallel task model. **Contents is a distinct workflow from building AI Inspection image-analysis.**

---

## J. Professional Decision Tree
See [decision-trees/CE-KB-PP-CONTENTS-001-tree.md](../decision-trees/CE-KB-PP-CONTENTS-001-tree.md) *(authored with the batch tree set).*

---

## K. Practical Claim Scenarios
1. **Supports recovery (hypothetical).** RCV policy; carrier paid ACV only; insured replaces and submits receipts; a $9k ring was scheduled. → Release recoverable depreciation; ring paid in full; approvable.
2. **Supports carrier / limits recovery (hypothetical).** Unscheduled jewelry stolen in a burglary; HO sublimit $1,500/theft. → Cap correctly applies; be candid (scheduling would have avoided it).
3. **Insufficient/contradictory (hypothetical).** Large contents claim, no receipts, guessed ages/values. → Reconstruct with bank/photo proxies; never fabricate specifics (misrepresentation risk); concede items that can't be substantiated.

---

## L. Professional Limitations
- **AI can identify:** inventory completeness, sublimit/scheduling gaps, the recoverable-depreciation opportunity, the restoration-vs-replacement split, the five-amount structure, missing proof/reports.
- **Requires human inspection:** restorability triage, non-restorable determination.
- **Requires licensed professional judgment:** contents-restoration salvageability; appraisal; CIH for contamination; forensic accounting (commercial stock).
- **Requires legal interpretation:** ACV definition + labor depreciation; concealment/fraud; mysterious disappearance; scheduled-item disputes.
- **Cannot be determined from evidence alone:** ownership/value without documentation; restorable vs. not without inspection.
- **Could invalidate the recommendation:** no proof of ownership; item genuinely restorable; correctly-applied sublimit; material misrepresentation/inflation.

---

## Sources
Consolidated in the Batch-3 source register *(authored with the batch)* — IDs PP-S1…PP-S24.

## Confidence & limitations
**Source-Verified.** Strong: Coverage C named-perils split, HO 04 90 recoverable-depreciation mechanic, sublimit structure + scheduling, restoration-vs-replacement triage, commercial BPP/stock/TI&B, concealment/fraud. Weak: all sublimit figures are typical/illustrative (VERIFY per policy/edition); form #s (CP 99 30) and some case holdings UNVERIFIED (KeyCite); labor-depreciation for contents largely untested; IICRC internal criteria + S740 pending.
