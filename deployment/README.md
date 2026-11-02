# Unattended worker — review package, NOT deployed

For the deployed supervised-pilot state, see [live pilot status](../docs/LIVE_PILOT_STATUS.md).
The defaults and review package described below remain disabled; the live pilot
uses separately recorded exact parameters and has not performed acquisition.

Baseline: migration `master`, commit `5060ca7f6de1630dafdedd7645350e74112a2ce1`.
Purpose: laptop-independent nightly acquisition and extraction in `us-east-2`.
No CodeCommit migration, CodePipeline, merge, AWS provisioning, schedule activation, or acquisition is part of this change.

## What is prepared

- `worker-stack.json`: locally generated CloudFormation; one EC2 instance, private/versioned S3 storage, separate worker/controller/scheduler roles, SNS topic without subscribers, SQS scheduler DLQ, Lambda controller, failure alarms, and four **DISABLED** schedules.
- `controller.py`: once-per-local-day admission, conservative monthly compute reservation, watchdog, cutoff, missed-run detection and morning reporting. Lambda concurrency is fixed at one. No worker-provided data can launch another instance.
- `worker-config.json`: acquisition false, notification readiness false, source retention null, actual token entitlements unverified. The worker refuses to run until these are explicitly resolved.
- `claim-engine-worker.service`: no automatic restarts, eight-hour maximum, subprocess-group termination, memory/CPU limits, root filesystem protection, stop-on-exit. The `/etc/claim-engine/APPROVED` marker is absent by default.
- `prepare-host.sh` and `image-lock.example.json`: image-build recipe and unresolved version/hash inputs. Not executed. No AMI is claimed to exist. The image must include the SSM agent, Python >=3.11, poppler, tesseract, AWS CLI, service user, and mount tooling.
- `checkpoint_tool.py`: offline initialization and checksum/schema/integrity-checked restore, refusing to overwrite an existing database.

The template needs a reviewed existing public subnet/VPC, an eligible Ubuntu x86 AMI, an existing secret ARN, and release/controller artifact locations. It cannot be deployed from the checked-in defaults without supplying these. Resource creation would start the EC2 instance briefly; first boot stages the pinned release, leaves the service disabled, and shuts down. Review the template and package hashes before any future deployment.

## Fixed operating policy

Timezone `America/Los_Angeles`: start 22:00, stop acquisition admission 05:30, external stop 06:00, independent morning report 07:00. Runtime is also bounded to eight elapsed hours; on the autumn DST transition it can stop before 06:00. Late starts after 22:15 are refused. Scheduler retry age is 60 seconds, retries zero, to prevent delayed daytime starts. Worker resumes the same nightly run after an interruption; duplicate successful-run delivery is a no-op.

Limits: 4 authenticated requests/minute, 40/hour, 100/rolling 24 hours; lower verified account limits take precedence. Every outbound API attempt, including retries and quota checks, consumes the local allowance. The current CourtListener usage endpoint has a separate upstream quota, but we count it locally for conservatism. Before each metadata attempt, inspect the account's current `user` quota and stop acquisition if exhausted/blocked/unavailable. Concurrent use of the same account can still cause a 429: respect it and its full `Retry-After`. No paid fetch endpoint is used.

20 newly accepted dockets/night, 2 GiB reserved download bytes/rolling day, 32 MiB/document, 2,000 pages/document, one worker, 2 GiB local free-space reserve. Download reservations consume the maximum object size, including failed attempts: actual transferred bytes may be much lower. Oversized sources are recorded as unresolved, not truncated and called complete. Quota waits checkpoint in short intervals; local extraction can continue after an acquisition limit.

## Checkpoints and data

SQLite WAL + synchronous FULL on the dedicated encrypted EBS data filesystem. Requests are reserved before sending, candidate page cursors and document references commit together, and each successful/failed page is recorded. Files use bounded streaming, SHA-256 content addressing, and atomic replacement. Separate source IDs can refer to the same stored PDF without losing either document record.

Only documents with every page successfully recovered as text/OCR are included in the committed complete-document publication. Blank or image-only pages that OCR cannot establish as readable remain incomplete; no 60% threshold. No claim of expert validation or human review is implied. Text and original source records may contain PII: all worker state remains private.

Every ~4 minutes of progress or quota waiting, back up SQLite using its online-backup API and upload checkpoint, checksum manifest and heartbeat. After a crash between checkpoint and manifest upload, retrieve the matching previous S3 versions before restore; a mismatch must fail validation. EBS stop/start retains the latest local state. Loss of EBS can require replay from the last backup (approximately five minutes of ordinary progress, longer during blocked storage operations). Never restore into a live database. New/empty state requires the explicit offline initialization step.

Complete outputs are immutable generations under the data directory with an atomically replaced `CURRENT.json` pointer. Source PDFs and intelligence generations currently stay on EBS; S3 receives the durable database checkpoint, checksum, heartbeat and reports. EBS-loss recovery can re-download source objects referenced in the database, but free-source availability is not guaranteed. Long-term source replication/retention is deliberately pending; do not enable unattended production use until this decision is approved.

## Spending boundaries

One pre-existing worker only. The worker role cannot start/create/resize instances, enlarge EBS, alter schedules or change IAM. The controller reserves eight hours per local day before start (failure does not refund it), caps reservations at 248/month, and checks a conservative $40 projected allocation. Its calculation reserves $13.30 fixed monthly allowance plus $0.0882/hour, even for the smaller worker. Independent cutoff/watchdog and systemd runtime limits complement each other.

The worker lists all S3 object versions before each upload and refuses an upload that would exceed 100 GiB retained allocation. This assumes a dedicated project bucket and no out-of-band concurrent writers. No automatic source or version deletion is configured while retention remains undecided. EBS is fixed at 70 GiB. Local journald is limited to 100 MiB/14 days; Lambda logs to 14 days. No NAT gateway, paid OCR, LLM, PACER, paid membership, always-on API, or load balancer.

This is a workflow allowance, not a billing-enforced account-wide hard cap. Rate changes, unrelated account activity, outages, administrator actions, AWS control failures, accumulated reports/versions and storage remaining after stop can still incur usage. Budget notifications supplement these controls; no budget is created by this template. Free-plan exhaustion/expiry can close access, so it is not a suitable long-term availability control.

## Account and price readiness

Read `FREE_PLAN_REVIEW.md`. Template defaults to the published Free-plan candidate `t3.small`, Standard CPU credits, one OCR process, MemoryMax=1500M. Throughput is unbenchmarked and CPU throttling/OOM remain possible; checkpoints permit retry. The previously proposed `t3.large` is excluded from allowed template values pending a separate plan/upgrade decision.

Indicative Ohio rates carried from the proposal: t3.small ~$0.0208/hour, gp3 ~$0.08/GiB-month, S3 Standard ~$0.023/GiB-month, IPv4 $0.005/hour, one Secrets Manager secret ~$0.40/month. 248 hours + 70 GiB EBS + 100 GiB S3 + $2–5 control/log/request allowance is approximately $17–20/month before credits. These are not a saved live account quote. The regional price feed and account-plan API were inaccessible through the current policy path. Capture a current regional AWS estimate before deployment; remaining $100 credit balance, expiration, account entitlements and payment status have not been independently read.

## Separate future approval gates

1. Independent review and approval of this code/diff. Run `python -m unittest discover -s tests -v` offline.
2. Confirm account plan/credits/expiration and exact service eligibility using read-only account APIs/console. Do not activate a Paid-only service as a test. No automatic upgrade or payment-method change.
3. Complete the image lock and benchmark local fixture extraction on the intended shape. Build/sign a release outside Git; include its exact commit and archive SHA-256. Package `controller.py` at ZIP root. No CI service is required.
4. Obtain deployment approval for exact account, existing VPC/subnet, AMI, IAM permissions and estimate. Review/create a CloudFormation change set only after that approval; this task creates none.
5. Before activation: confirm SNS email (still pending), source retention/replication (still pending), verified CourtListener limits/account allocation, exact private secret ARN and regional network endpoints. Store token value directly in Secrets Manager, never in templates, user data, argv, logs or Git. Worker only reads its exact secret; no automatic promotion or secret rotation is assumed.
6. Mount the dedicated data volume at `/var/lib/claim-engine` using its verified EBS volume ID/UUID. Never format an unidentified device. Fresh volume formatting requires explicit confirmation that it is empty. Ensure service-user ownership, fail boot/service startup if the mount is absent, initialize or restore state, stage the candidate queue (separate acquisition approval), and verify operator permissions with offline fixtures.
7. A separate activation review must fill config, set release identity, install an approved marker, enable the boot service, set controller READY, and enable schedules. No activation script does this implicitly. Keep them disabled until acquisition is explicitly approved.

## Permission boundaries for review

Worker: exact Secrets Manager GetSecretValue; bucket listing/versions, project checkpoint/report/heartbeat puts, project reads, exact release object read; SSM control channels and instance registration. No delete, EC2 lifecycle, IAM or schedule privileges. SSM operators have OS access and therefore indirect access to the worker role; restrict them accordingly.

Controller: describe instances, start/stop the one worker ARN, control-prefix reads/writes, report reads, project SNS publish and its log stream writes. Scheduler: invoke only that Lambda; send only to its DLQ. Provisioner permissions are separate: scoped CloudFormation, these resource lifecycles, IAM role/profile provisioning and PassRole only to EC2/Lambda/Scheduler, plus artifact publication. The template creates no notification subscriber, acquisition token or billing-plan change.

## Rollback

Disable starts first, stop the worker, retain EBS and S3, and restore the preceding pinned release/checkpoint only after source/reference validation. Never delete source data or historical deliverables as rollback cleanup without a retention decision. Retained EBS/S3 continue consuming credits/storage charges. No merge or rollback operation was performed here.

After committing the reviewed branch, `python deployment/build_review_artifacts.py --output /workspace/work/claim-engine-review` creates a Git-pinned release TAR, controller ZIP, and hash manifest outside the repository. It never uploads anything. The full patch can be exported with `git diff --binary 5060ca7f6de1630dafdedd7645350e74112a2ce1 HEAD > /workspace/work/claim-engine-review/review.patch`.
