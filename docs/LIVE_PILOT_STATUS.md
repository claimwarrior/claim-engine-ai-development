# Live pilot deployment status — October 23, 2026 (America/Los_Angeles)

October 24 update: terminal AWS authentication expired and the detached login
process was lost across an environment restart. No new authorization code is being
requested. [Authenticated CloudShell activation](../deployment/CLOUDSHELL_ACTIVATION.md)
is prepared and tested offline, using the existing deployment. It has not been
executed in AWS; the deployment/acquisition observations below remain historical.

The pilot infrastructure is deployed in account `020435124848`, `us-east-2`.
**The supervised acquisition pilot has not run. No live documents were downloaded.**
The worker is verified STOPPED while awaiting confirmation; the temporary one-time
cutoff was removed after stopped state was verified. The current blocker is the
SNS subscription confirmation email sent to
`ceo@claimwarriors.com`; AWS still reports `PendingConfirmation`.

## Deployed release and resources

- Code release: `153f03b8df91cddc3b040b6c059117b083fcc063`, extending PR #1's
  `9f55e4366254618e0ff19e6ad6943b22d0d9127a` with the explicitly bounded supervised-pilot option.
- Release TAR SHA-256: `ac52f10bb2034c0b17412f635b8b36b730bda3e695cdafb15a1ee44c3eca0f13`.
  Its uploaded S3 copy was downloaded and independently checksum-verified.
- Worker stack: `claim-engine-pilot` (`CREATE_COMPLETE`).
- Worker: `i-01ddf80463d9c2964`, `t3.small`, no inbound security-group rules,
  IMDSv2 required, Standard CPU credits, encrypted 20 GiB root and 50 GiB data volumes.
- Data volume: `vol-0d05d0ba73274e3b0`, filesystem UUID
  `a903c6c6-4a68-4627-b594-ac5453f8d6a0`, mounted at `/var/lib/claim-engine`.
  Its exact attachment, size, encryption, empty snapshot origin, device serial and
  absence of filesystem signatures were checked before initializing this new volume.
- Verified AMI: `ami-020a752f9f7110a66`; Ubuntu 24.04, Python 3.12.3,
  poppler 24.02.0, tesseract 5.3.4, AWS CLI 2.38.5, SSM 3.3.4793.0.
  Tool package versions and CLI/snap checksums are recorded on the host.
- Private/versioned/encrypted checkpoint bucket: `claim-engine-pilot-artifacts-ffr1qkexcoft`.
- Private release bucket: `claim-engine-release-020435124848-us-east-2`.
- Alert topic: `arn:aws:sns:us-east-2:020435124848:claim-engine-pilot-alerts`,
  managed by stack `claim-engine-alerts`.
- The temporary image builder and its IAM profile/role/security group were removed;
  stack `claim-engine-image-build` now holds private release storage and TLS policy.

The worker's only Secrets Manager grant is `GetSecretValue` on exactly:
`arn:aws:secretsmanager:us-east-2:020435124848:secret:claim-engine/courtlistener-api-token-wTqzLf`.
No token value was printed, checked into Git, or stored in a token file. Retrieval
through the actual instance role and authenticated CourtListener access succeeded.
IAM's principal simulator reported an organization denial; actual role retrieval
succeeded, so that simulator result is not evidence of a live retrieval failure.

## Completed preflight

- Terminal STS verified account `020435124848`. The owner separately verified
  PAID/ACTIVE, $100 credits and t3.small eligibility in CloudShell. No account plan,
  payment method, or support plan was changed.
- Network-enabled terminal commands use the configured proxy and one fixed set of
  writable authentication paths. GitHub, required AWS deployment operations and S3
  artifact transfer work. Free Tier remains blocked by the proxy's upstream-address
  approval; it was not bypassed.
- Current Ohio price reads confirm EC2 $0.0208/hour, IPv4 $0.005/hour, gp3
  $0.08/GB-month, S3 Standard first-tier $0.023/GB-month and one secret $0.40/month.
  The prior $17–20/month operating estimate excludes temporary build/image storage
  and is not an account-wide billing cap. Retained storage consumes credits after stop.
- All 54 tests passed locally and on the actual t3.small, including real poppler
  fixture processing. An actual systemd signal-stop fixture wrote a durable checkpoint.
- Offline checkpoint restore/integrity validation passed on the host. The service
  user uploaded real checkpoint/manifest/heartbeat objects via the instance role;
  the downloaded checkpoint matched its SHA-256 manifest.
- A cold EC2 stop/start verified automatic data-volume mounting, SQLite integrity,
  persisted request accounting, disabled services and absent approval markers.
- Live CourtListener usage reported user limits 20/minute, 250/hour and 1,000/day,
  with 943 daily requests remaining at preflight. These are observations, not a
  permanent entitlement. The pilot is reduced to 4/minute, 20/hour and 30/day,
  counting usage checks and retries locally and leaving capacity for other clients.

## Activation state and remaining work

Both worker services remain disabled, acquisition and notification readiness are
false, and neither approval marker is installed. All four overnight schedules are
DISABLED, controller READY is false, and Lambda reserved concurrency is zero.
The account's total Lambda concurrency quota is 10; the reviewed controller requires
reserved concurrency 1 before nightly operation. Do not activate it with that
requirement unresolved.

The owner approved private retention only for the supervised pilot. No automatic
source deletion, external distribution, PACER purchase, paid LLM call, or production
CRM ingestion is enabled. Production retention remains outside this pilot approval.

After AWS confirms the alert subscription: publish a test notification, arm a fresh
one-time stop-only Scheduler cutoff scoped to this exact worker, then run the prepared
single-docket metadata lead under the explicit 1,200-second pilot option. The systemd
unit is capped at 25 minutes; the independent cloud cutoff is 30 minutes. Confirm
actual output counts, page completeness, checkpoints and stopped state before
considering any overnight activation. Metadata-qualified dockets are not verified
cases or expert-approved evidence.

The prepared candidate is public docket metadata lead `61586764`, from the existing
candidate_dockets_leads.csv. It remains unverified until live resolution and reading.
Do not treat any preflight fixture or quota check as successful live acquisition.
