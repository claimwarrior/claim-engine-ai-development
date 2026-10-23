# Independent review: unattended worker and evidence integrity

Baseline `5060ca7f6de1630dafdedd7645350e74112a2ce1` (migration master).
Review branch: `review/unattended-worker`. Local only; not merged or pushed.

## Verified code changes

- Gate no longer accepts nonempty strings as contradiction evidence. Requires issue-specific structured active evidence, source document/page, matching carrier statement/source, explicit relevance and contradiction explanation, named review, conflict/missing-evidence review, and a cited rationale. Each gate can fail independently. Mere adverse carrier wording is not independent support for the carrier. Historical descriptions cannot establish active-claim facts.
- Carrier strings without a cited source are assertions, not documented positions. The library accepts structured source/review attestations from its caller; authenticating/verifying those source documents and authorizing access remains the consuming application's responsibility. This is not a new CRM or trusted document-store service.
- Complaint/answer indicators override court-caption heuristics. Court decision authorship requires a judicial document title, judicial act and judicial signature indicator. Adverse language alone does not imply a carrier speaker. Explicit allegations precede finding/outcome patterns. These remain conservative regex heuristics, not expert validation.
- `FULLY_READ` requires successful extraction/OCR for every page. Page identities are preserved and OCR failures remain explicit. Scheduled processing has no 150-/30-page silent truncation. A documented safety limit rejects >2,000-page documents instead of claiming completion.
- Regex relationship labels use `POTENTIAL_CONTRADICTION` and remain `PROVISIONAL_AI_DERIVED`; no keyword comparison becomes an evidence-gate contradiction. Derived issue records are provisional too.
- Exactly 112 archival v1.3/v1.2.1 document ID/hash conflicts reproduced. `REVIEW_SOURCE_REFERENCE_CONFLICTS.json` is an additive audit, not a rewrite. `pipeline/reference_integrity.py` refuses ambiguous references; consumers of historical data must use version + hash. New worker IDs have a separate source-derived namespace and outputs carry dataset/document/hash references.
- Packaged v1.2.1 retrieval resolves its actual 01/02 directories instead of a nonexistent relative data directory. No data is copied to fabricate a missing directory. Retrieval regression loads real archived records in an isolated offline subprocess.
- `analyze_issue_op` requires a mechanism and runs/scopes only the selected issues; unknown targets return no strategy, never the whole claim's strategy.
- Promotion validates issue-schema candidates. Retrieval reloads latest approved states on each search, using the version log as authority; rejection/supersession removes a record. Legacy free-form approved candidates are excluded and the retrieval capability metadata discloses the schema limitation. They are not silently fabricated into issues. Source directories are explicit: pass the directory containing the retrieval `claim_issues.jsonl` as the promotion data directory.
- New single-worker pipeline has rolling quota reservations, current shared-account usage checks, full retry delay, bounded retry exhaustion, persisted pagination cursors, transactional candidate/document/page checkpoints, stable IDs, atomic hashed downloads, content dedup without missing references, consistent SQLite backups, signal recovery and immutable complete-output generations.
- Legacy acquisition positional entrypoint is retired. Legacy downloader was repaired for atomic bounded downloads/materialized dedup targets, but is not the scheduled worker path. Historical scripts remain research tools and are not a claim that every old acquisition script is production-hardened.

## Schema/API changes

1. Gate callers previously providing strings now receive INSUFFICIENT EVIDENCE. New optional keyword inputs: `issue_mechanism`, `carrier_source`, `conflict_review`, `source_rationale`, `supporting_evidence`. Contradicting/supporting records must also occur in `active_claim_evidence`. See positive and negative fixtures in tests/test_acceptance.py for the complete reviewed citation contract.
2. Active overview uses `[ACTIVE]_supplied_facts`, not a claim that unverified user inputs are documented. Evidence-assessment lists include only accepted issue-specific evidence; historical statement types are not invented from a documented-position flag.

3. `analyze_issue` requires `issue_mechanism`. No fallback to a random first issue.
4. New IDs: CE-CASE-v2 / CE-DOC-v2 / CE-PROP-v2 hash namespaces; no remapping of existing JSONL IDs. New proposition `source_document_ref` includes dataset version and source hash. IDs remain stable across retries. Legacy computed issues/relationships also use content-derived hash IDs for future runs.
5. `POTENTIAL_CONTRADICTION` replaces asserted `CONTRADICTS` in newly generated regex relationship output. Existing artifacts retain their original labels and need explicit downstream migration/audit before combined use.
6. Transactional state schema includes request/byte reservations, candidates, documents, pages, settings and runs. Restore validates schema/integrity/checksum. No automatic migration of arbitrary legacy state is attempted.
7. `ocr_required` means an unmet OCR need; `ocr_used` records use of OCR. The new worker's canonical page queue is SQLite; legacy sidecar status files are not used by it.
8. Promotion candidates must contain the issue-index fields and source citations. Version logs are the live index source; `approved_knowledge.jsonl` remains an audit export. Free-form old candidates require separate approved schema migration.

## Offline acceptance coverage

Run `python -m unittest discover -s tests -v`. Tests block Python socket connections and use fake AWS/HTTP clients. Generated PDFs are local fixtures, not source acquisition. Includes:

- Unrelated plumbing invoice/hail regression; each gate independently missing; source-less carrier assertions; no unsupported carrier inference.
- Complaint court caption, genuine judicial indicators, pleading allegations and page completeness.
- Actual Poppler extraction of a generated PDF; OCR queue, failed page handling and resume without rereading completed pages.
- Real archival conflict count, qualified references, packaged retrieval, issue-only responses, promotion visibility and rejection removal.
- Rolling quotas across restart, retry attempt accounting, 429 persistence/full delay, shared account exhaustion, pagination/path validation, byte limits, truncation, atomic download and dedup references.
- Worker success, duplicate run no-op, interruption/resume, download reuse, failure redaction, checkpoint-upload failure.
- Disabled gates, DST window, monthly admission bounds, stale heartbeat shutdown, missed-run alert deduplication, independent cutoff and morning report.

CloudFormation is checked locally with cfn-lint; no AWS validate/deploy call. systemd-analyze could not run in this managed sandbox (`SO_PASSCRED: Operation not permitted`); a host-level service test remains required. No live EC2, AWS event delivery, SSM session, email confirmation, source token, real CourtListener quota or source download is exercised. Fault-injection tests simulate interruptions; they do not prove filesystem behavior under actual power loss.

## Unresolved source/account limitations

Historical ambiguous IDs, original hashes, page availability and classification errors in existing deliverables are retained, not corrected by changing their references. Do not combine archives by bare document ID. The audit identifies ambiguity; source re-verification and an approved crosswalk are separate work. New classification is heuristic and requires held-out source review before production trust.

Free-plan support and price estimates are documented in deployment/FREE_PLAN_REVIEW.md. Account-plan API was blocked by the runtime network path. No-card signup is supported by current AWS guidance, but exact credit balance, expiry and per-service access are unverified. The t3.large proposal is excluded; t3.small is a candidate, not a performance or entitlement guarantee.

Source retention/replication and notification email remain PENDING. Durable source PDFs currently remain on EBS; uploaded SQLite checkpoints retain extracted text and references. EBS-loss recovery depends on original sources remaining retrievable. No deletion lifecycle, email subscription, token creation, paid upgrade or schedule activation is included.

## Reviewer commands

```
git diff 5060ca7f6de1630dafdedd7645350e74112a2ce1...review/unattended-worker --stat
git diff 5060ca7f6de1630dafdedd7645350e74112a2ce1...review/unattended-worker
python -m unittest discover -s tests -v
python deployment/build_template.py
# With cfn-lint installed outside the repo:
cfn-lint deployment/worker-stack.json
```

No merge, deployment, acquisition, AWS resource creation, CodeCommit, CodePipeline or notification sending occurred.

## Recorded validation result

44 offline acceptance tests passed, including real Poppler fixture extraction. CloudFormation cfn-lint returned exit 0; Python compileall, bash syntax and git diff whitespace checks passed. Full test log and locally built artifacts are kept outside Git in `/workspace/work/claim-engine-review/`. No live service integration or systemd host validation is implied.
