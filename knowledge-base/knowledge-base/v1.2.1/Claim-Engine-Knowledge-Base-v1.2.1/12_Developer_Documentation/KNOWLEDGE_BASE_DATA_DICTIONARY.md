# Knowledge Base Data Dictionary (v1.2)

## Identifiers
- `CE-INTEL-<case>` case intelligence record; `CE-ISSUE-NNNN` issue; `CE-PROP-NNNN` evidence proposition; `DM-*` damage mechanism; `PB-*` playbook; `CE-CAND-*` ingestion candidate.

## Core entities
- **case_intelligence** (01): per-case loss/carrier/investigation/estimate + knowledge_categories (6, never merged).
- **issue** (02): parent_case, damage_mechanism (follows the passage), disputed_building_component, carrier_position{documented,statement,source_file,source_page}, investigation_methods, outcome, confidence, verification_status.
- **evidence_proposition** (03): disputed_question, documented_finding, evidence_type, possible_relevance, limitations, provenance; classified via evidence_issue_relationships (SUPPORTS_CARRIER | CONTRADICTS_CARRIER | SUPPORTS_POLICYHOLDER | SUPPORTS_ALTERNATIVE_HYPOTHESIS | INCONCLUSIVE | UNRELATED | UNVERIFIABLE).
- **damage_mechanism** (04): technical_explanation, observable_indicators, alternatives, testing_methods, questions_for_{inspectors,engineers,estimators}, historical_case_references, provenance.
- **playbook** (05): conditional — triggering_conditions, carrier_arguments, evidence_supporting_carrier, evidence_for_challenge, alternatives, investigation, policy_questions, referral_triggers, historical_case_references, source_and_verification_status.

## Status / provenance
`verification_status`: SOURCE_EXTRACTED | AI_DERIVED | PENDING_REVIEW | EXPERT_APPROVED | REJECTED | SUPERSEDED.
`provenance` (knowledge): source_confirmed | expert_opinion | court_finding | researcher_derived | general_technical_guidance | unverified_hypothesis.
`recommendation`: CHALLENGE SUPPORTABLE | CARRIER POSITION POTENTIALLY SUPPORTED | INSUFFICIENT EVIDENCE.

## Relationships
issue_relationships (same mechanism/component/ground); evidence_issue_relationships (proposition->issue classification); playbook_relationships (same category); knowledge_relationships (denial->mechanism->investigation->playbook); source_reference_index (record->document->page).
