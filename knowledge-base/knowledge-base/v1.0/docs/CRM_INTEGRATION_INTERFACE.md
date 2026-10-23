# Future CRM Integration Interface (Design Only — not implemented)

The knowledge layer is standalone now. This specifies the contract a future Claim Engine Copilot would use. **No CRM screens, tenant permissions, or live integrations are built here.**

## Input the Copilot would receive (from the ACTIVE claim)
`{ claim_id, loss_type, property_type, jurisdiction(state), claim_stage, policy_and_endorsements, carrier_correspondence, denial_letter, inspection_findings, photographs, estimates, engineering_reports, claim_notes }`

## What the Copilot returns
`{ claim_analysis, evidence_gaps, competing_causation_hypotheses, suggested_investigations, estimate_review_opportunities, carrier_response_prep, attorney_referral_prep, historical_case_citations[] }`

## Processing contract
1. Build a query + structured filters from the active claim.
2. Call `retrieve.search(...)` against the historical knowledge base.
3. Compose the output, **labeling every element** as either `[ACTIVE CLAIM]` (from the customer's file) or `[HISTORICAL KB]` (retrieved from CourtListener-derived records, with case id + page).
4. Emit a 3-tier recommendation and the attorney-prep checklist.

## Separation & privacy rules (mandatory)
- **Active-claim data and historical knowledge are never merged** in the output — they are separately labeled.
- **One customer's confidential claim data is never used to answer another customer's question** without authorization. The historical KB (public CourtListener-derived, de-identified) is the only cross-customer knowledge source.
- Historical records are de-identified; active-claim PII stays within the customer's tenant (enforced at integration time, not here).
