# Claim Engine v1.3 Expansion - Pilot & Final Report

## Acquisition

- Candidate dockets reviewed: see 16_Knowledge_Coverage; accepted = 20
- Accepted cases: **20**
- Tier A: 6 | Tier B: 10 | Tier C: 2
- Acquisition cost: **$0** (free RECAP is_available documents only; no PACER/paid charges)

## Case coverage (new)

- water_plumbing: 5
- roof_wind_hail: 4
- structural_foundation: 4
- commercial_bi: 3
- other_losses: 2
- fire_smoke: 2

## Source evidence (downloaded documents by type)

- Denial/coverage letters: 0
- Engineer reports: 6 | Technical reports: 0
- Estimates: 11 | Expert reports: 27
- Policies: 6 | Photos: 2 | Depositions: 2
- Court decisions: 28

## Knowledge extraction

- New issue records: 8
- Evidence propositions: 372
- Evidence relationships: 102
- Reusable intelligence lessons: 12

  Proposition statement types: OTHER_SUBSTANTIVE_SOURCE_FACT 106 | POLICYHOLDER_ALLEGATION 56 | ESTIMATE_FINDING 52 | COURT_FINDING 36 | COURT_PROCEDURAL_RULING 35 | POLICY_LANGUAGE 30 | CARRIER_STATEMENT 20 | DOCUMENTED_OUTCOME 11 | INSPECTION_OBSERVATION 10 | EXPERT_OPINION 9 | ENGINEER_OPINION_UNSPECIFIED 6 | COURT_REPORTED_CARRIER_POSITION 1

## Document reading coverage (Phase 11 - read-first)

- Documents processed: 112
- FULLY_READ: 86 | PARTIALLY_READ: 1 | NOT_RELEVANT: 25
- OCR_REQUIRED: 0 | OCR_FAILED: 0 | INACCESSIBLE: 0
- Cases with a carrier determination (read): 7
- Cases with engineering/expert evidence (read): 8
- Cases with competing technical evidence (read): 0
- Cases with estimate evidence (read): 10
- Cases deferred after reading (procedural/unsupported only): 2
  Tiers here are CONTENT-based (recomputed from read evidence), not docket-title based.

## Source traceability

- Original documents acquired: 112
- Documents mapped to >=1 proposition: 70
- Documents needing OCR (no text layer): 0

## Quality metrics

- accepted_cases: 20
- pct_with_substantive_evidence: 70.0
- pct_with_documented_carrier_position: 35.0
- pct_with_engineering_evidence: 15.0
- pct_with_competing_technical_evidence: 0.0
- pct_with_estimate_evidence: 50.0
- pct_with_identifiable_outcome: 20.0
- pct_propositions_with_pinpoint_source: 100.0
- pct_intelligence_records_resolving_to_source: 100.0

## Combined knowledge base

- Original v1.2.1 cases: 359
- New v1.3 accepted cases: 20
- Combined: **379**

## Honesty

- Speaker never inferred from filing party; engineer retaining party only where stated in text
  (else ENGINEER_OPINION_UNSPECIFIED).
- Phase-8 exclusions enforced (attorney/correspondence headers, prayers, policy-as-carrier,
  depo-questions, allegations-as-engineering all filtered).
- Every proposition is SOURCE_EXTRACTED (automated, not expert-verified); relationships/strategy
  hypotheses are AI_DERIVED. Reusable lessons label Historical fact vs Transferable inference vs
  General guidance vs AI-derived hypothesis.
- v1.2.1 preserved untouched; this is a separate expansion dataset to be merged by the dev team.