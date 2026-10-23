# Structured Playbook Record — Schema (V3-aligned)

**Version:** v0.2 · **Updated:** 2026-10-16
Every `structured-records/*.json` validates against this shape. The JSON is the **source of truth**; the `playbooks/*.md` human record must agree with it (QC #12). Qualifications and professional-review requirements are **fields**, never stripped on ingestion.

```jsonc
{
  "playbook_id": "CE-KB-PA-ROOFHAIL-001",        // stable; never reused
  "version": "0.2.0",
  "title": "string",
  "review_status": "Research Draft",              // enum, see below
  "last_verification_date": "2026-10-16",
  "specialist_disciplines": ["public_adjuster","roofing","forensic_engineer","estimator"],
  "primary_discipline": "public_adjuster",
  "loss_types": ["hail"],                          // from inventory L-codes / names
  "property_types": ["residential","commercial"],  // or specific R/C codes
  "components": ["roof_covering_asphalt_shingle","soft_metals"],
  "claim_stages": ["inspection","scope","negotiation","appraisal"],
  "jurisdictions": ["US-GENERAL"],                 // or ["US-IA","US-FL",...] for jx-specific nodes

  "professional_understanding": "string (A)",
  "does_not_apply_when": ["string", "..."],

  "detection_triggers": [{
    "trigger_id": "T1",
    "source_type": "carrier_estimate | policy | photo | moisture_reading | roof_measurement | invoice | payment | carrier_email | employee_comment | task | stage_change | customer_comm | engineering_report",
    "observable": "string",
    "detection_logic": "string",
    "logic_kind": "deterministic | ai_interpretation",
    "required_corroboration": ["string"],
    "false_positive_conditions": ["string"],
    "recommended_ai_action": "string",
    "urgency": "low | medium | high | critical",
    "specialist": "string"
  }],

  "investigation_steps": [{
    "step_id": "I1",
    "action": "string",
    "review_first": true,
    "questions": ["string"],
    "records_to_compare": ["string"],
    "photos_required": ["string"],
    "measurements_required": ["string"],
    "alternative_explanations": ["string"],
    "requires_onsite_verification": false,
    "escalate_to_specialist": "none | string",
    "supports_conclusion": ["string"],
    "would_weaken_conclusion": ["string"]
  }],

  "evidence_requirements": {
    "minimum_to_initiate": ["string"],
    "preliminary_recommendation": ["string"],
    "supported_demand": ["string"],
    "requires_professional_verification": ["string"],
    "missing_blocks_conclusion": ["string"]
  },

  "carrier_positions": [{
    "position": "string",
    "evidence_supporting": ["string"],
    "evidence_contradicting": ["string"],
    "policy_considerations": ["string"],
    "when_carrier_may_be_correct": "string",
    "professional_response": "string",
    "escalation": "string"
  }],

  "policy_legal_regulatory": [{
    "concept": "string",
    "scope": "national_concept | jurisdiction_specific",
    "jurisdiction": "US-XX | US-GENERAL",
    "authority_type": "statute | regulation | doi_bulletin | case_law | policy_form | building_code | license_rule",
    "summary": "string",
    "citation": "string",
    "applicability_limitation": "string",
    "requires_attorney_review": true,
    "source_ids": ["SRC-..."]
  }],

  "technical_authorities": [{
    "topic": "string",
    "authority": "IICRC | ASTM | ANSI | NFPA | ICC | ASCE | FEMA | NIST | NRCA | IBHS | HAAG | manufacturer | other",
    "summary": "string",
    "citation": "string",
    "verification_status": "verified_full_text | verified_summary | unverified_paywalled",
    "source_ids": ["SRC-..."]
  }],

  "find_the_money": [{
    "opportunity_id": "M1",
    "category": "string",
    "what_may_be_overlooked": "string",
    "coverage_that_may_apply": "string",
    "supporting_evidence": ["string"],
    "exclusions_limitations": ["string"],
    "calculation_method": "string",
    "may_already_be_paid": "string",
    "overlaps_with": ["opportunity_id or playbook_id"],
    "additional_documentation_needed": ["string"],
    "amounts": {
      "potential": null, "evidence_supported": null,
      "requested": null, "approved": null, "actually_recovered": null
    },
    "amount_note": "amounts are POTENTIAL unless explicitly supported; never describe potential as owed/recovered"
  }],

  "next_best_actions": [{
    "action_id": "A1",
    "action": "string",
    "trigger": "string",
    "reason": "string",
    "evidence_basis": ["string"],
    "priority": "low | medium | high | critical",
    "responsible_role": "string",
    "expected_result": "string",
    "required_approval": "none | adjuster | attorney | manager | licensed_professional",
    "crm_task_mapping_note": "maps to existing Assembly Line workflow; no parallel task model"
  }],

  "decision_tree_ref": "decision-trees/CE-KB-...-tree.md",

  "scenarios": [{
    "scenario_id": "S1",
    "type": "supports_recovery | supports_carrier_or_limits | insufficient_or_contradictory",
    "facts": "string",
    "analysis": "string",
    "outcome": "string",
    "label": "hypothetical | published_case",
    "case_citation": "string-or-null"
  }],

  "professional_limitations": {
    "ai_can_identify": ["string"],
    "requires_human_inspection": ["string"],
    "requires_licensed_professional_judgment": ["string"],
    "requires_legal_interpretation": ["string"],
    "cannot_be_determined_from_evidence": ["string"],
    "could_invalidate_recommendation": ["string"]
  },

  "related_playbooks": ["CE-KB-..."],
  "source_references": ["SRC-..."],         // resolve against source-register/
  "confidence_limitations": "string",
  "change_log_ref": "change-log/v0.1-to-v0.2-changelog.md"
}
```

### `review_status` enum (V0.2 Part 6)
`Research Draft` → `Source-Verified` → `Expert Review Required` → `Expert-Approved` → `Competency-Tested` → `Validated` → `Needs Revalidation`

`Expert-Approved` and `Validated` are assigned **only after genuine qualified human review** + the required competency tests. The AI author sets records no higher than **Source-Verified**.

### JSONL option
For bulk ingestion, records may be concatenated one-per-line into `structured-records/batch-N.jsonl`. The pretty-printed per-playbook `.json` files remain the editable human-review form.
