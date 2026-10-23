# Claim Engine Knowledge Base - v1.2.1 (Complete Historical Case Intelligence Extraction)

Builds on v1.2 **append-only** (all v1.2 files preserved verbatim; ids stable). v1.2.1 adds the complete
historical extraction across all 359 cases plus evidence relationships, reusable intelligence, a source
manifest, and a per-case completion manifest.

## v1.2 baseline -> v1.2.1 actual

| Metric | v1.2 baseline | v1.2.1 actual |
|---|---|---|
| Cases covered (completion manifest) | 359 (records) | 359 (every case, 5 statuses) |
| Evidence propositions | 92 | 3008 |
| Issue records | 308 | 424 (116 new, v1.2 preserved) |
| Evidence relationships | 0 (not in v1.2) | 689 |
| Reusable intelligence lessons | 0 (not in v1.2) | 19 |
| Source documents inventoried (hashed) | - | 509 (2.47 GB, manifest not bundled) |
| Package folders | 12 | 15 |

### Completion status (all 359 cases)

FULLY_EXTRACTED 140 | PARTIALLY_EXTRACTED 138 | SOURCE_LIMITED 9 | REFERENCE_ONLY 47 | SOURCE_UNAVAILABLE 25

### Proposition statement types (v1.2.1)

  CARRIER_STATEMENT 542 | POLICYHOLDER_ALLEGATION 529 | OTHER_SOURCE_FACT 482 | ESTIMATE_FINDING 440 | COURT_PROCEDURAL_RULING 371 | POLICY_LANGUAGE 304 | INSPECTION_OBSERVATION 127 | ENGINEER_OPINION 116 | EXPERT_OPINION 71 | COURT_FINDING 26

## Honesty spine (unchanged from v1.1/v1.2)

- No invented issues, carrier positions, expert findings, evidence, or outcomes.
- An allegation is never labeled a court finding; a prayer for relief is never an outcome;
  policy wording is never a carrier conclusion; a disclaimer is never an engineer opinion.
- Every proposition is `SOURCE_EXTRACTED` via **automated classification - not expert-verified**;
  `evidentiary_limitations` says so on each record. Extraction completion != verification.
- DOCUMENTED_OUTCOME is intentionally small: these filings are mostly complaints/motions/reports,
  not final judgments, so genuine docketed outcomes are rare - not padded.

## Folders

01-12 preserved from v1.2 (11_Source_References enriched with the Phase-5 manifest).
13_Evidence_Relationships | 14_Reusable_Claim_Intelligence | 15_Case_Completion_Manifest = new.

## New/changed files vs v1.2

- 02_Issue_Level_Intelligence/claim_issues_v121.jsonl (308 v1.2 + 116 new; see `origin` field)
- 03_Evidence_Intelligence/evidence_propositions_v121.jsonl (expanded, 11-type, de-identified)
- 11_Source_References/SOURCE_DOCUMENT_MANIFEST.jsonl + SOURCE_TO_INTELLIGENCE_MAPPING.jsonl + SOURCE_RECOVERY_STATUS.md
- 13/* 14/* 15/* (new folders)
