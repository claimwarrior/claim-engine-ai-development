# Live pilot preparation

The owner authorized preparing and activating a bounded live pilot on 2026-10-23.
Notification recipient: `ceo@claimwarriors.com` (SNS confirmation required).
The owner confirms they have a CourtListener token. Its value has not been received,
stored, or requested in chat. Enter it directly into AWS Secrets Manager.

## Verification performed here

The original 44 offline tests pass. Seven additional independent-review regressions
also pass (51 total): unsupported factual triggers, valid opinions mentioning complaints,
strict promotion citations, slow-quota deadline overrun, duplicate proposition IDs,
deadline deferral/resume, and complaint-only docket rejection.

Metadata acceptance uses the existing A/B high-value ranking, not proof of evidence
content. Other document tiers remain in state as `not_qualified` and are not downloaded.
Report accepted counts mean metadata-qualified dockets; original findings remain
automated, provisional, and source-cited. No expert approval is implied.

The worker checkpoint role can read historical checkpoint object versions for the
documented checksum-matched recovery procedure. It cannot delete sources or provision
resources. All four schedules and the controller READY setting remain disabled in
the template until host, account, token, email and fixture checks succeed.

## Remaining live prerequisites (not claimed complete)

1. Run from a cloud environment with the current AWS network policy and authenticated
   `claim-engine` profile. Confirm STS account `020435124848`; region `us-east-2`.
   This preparation session has no AWS CLI/profile or injected identity and its AWS
   download connection fails at its proxy. Its applied policy omits the AWS hosts.
2. Confirm Free-plan service eligibility, credit balance and region prices read-only.
   Do not upgrade the plan or add paid support. Planning allocation is $40/month,
   not an account-level guaranteed hard cap. Confirm exact change set before execution.
3. Build and verify the intended AMI/image lock; validate systemd on that host, mount
   the dedicated data volume by verified identity, and initialize durable state.
4. Create a private secret and have the owner enter the token in AWS Console. Retrieve
   only via the restricted instance role. Verify the live usage endpoint schema/limits
   and reserve quota for other clients; do not assume the legacy 1,000/day entitlement.
5. Configure/confirm the SNS recipient, and seed a bounded property-insurance candidate
   queue from public metadata. Metadata-only insurance leads are not verified cases.
6. Test fixture processing, signal recovery, heartbeat, and independent stop controls
   on the host before admitting real documents. Run one bounded pilot before recurring
   operation. Keep source PDFs private with no automatic deletion pending a retention
   decision; pause before storage limits. No distribution or production CRM ingestion.
7. Only after those checks, record exact release hash, enable the reviewed config and
   boot service, and enable appropriate schedules. Verify running state/heartbeat and
   actual output counts. A successful login or deployment is not proof of acquisition.

Default pilot maxima: 100 authenticated requests per rolling day (including usage
checks/retries), 20 A/B metadata-qualified dockets, 2 GiB reserved downloads, eight
hours, one instance, no PACER charges, no paid LLM calls. Account limits may be lower.

100,000 evidence-rich cases is a long-term target, not promised available inventory
or a one-night deliverable. Measure actual source yield and quality before scaling.

No AWS resources or acquisition were created in the preparation session.
