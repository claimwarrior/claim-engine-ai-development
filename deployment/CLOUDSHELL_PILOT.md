# Activate the existing supervised pilot from CloudShell

This launcher uses the AWS console's CloudShell session, not `aws login`. It is
specific to the existing Ohio pilot stack. Expected account, alert email and
previously verified filesystem UUID are supplied at runtime; resource IDs are
resolved from CloudFormation. It never rebuilds infrastructure or retrieves a token in
CloudShell. The existing worker uses its instance role and exact Secrets Manager ARN.

1. Download `activate-existing-pilot.py` using GitHub's **Download raw file** button.
2. In AWS CloudShell (Ohio), choose **Actions → Upload file** and upload it.
3. Run:

```bash
python3 activate-existing-pilot.py --account ACCOUNT_ID --email ALERT_EMAIL --volume-uuid DATA_FILESYSTEM_UUID --run-pilot
```

Keep CloudShell open until it prints the result and **Worker stopped and verified**.
The actual live test may run for approximately 20 minutes, plus boot and shutdown.
No token, GitHub login, package install, or credential-code exchange is needed.

The launcher first checks the account, existing stopped worker, encrypted attached
data volume, secret metadata, private bucket, disabled existing schedules and
confirmed email supplied at runtime. Missing readiness stops it before compute.
On the host it verifies pinned code hashes, exact mounted data UUID, database
integrity, disabled services, no unresolved prior run, and a single-docket queue.

Before starting compute it creates a temporary stop-only Scheduler role and an
independent one-time 30-minute cutoff for this exact EC2 instance. It launches the
reviewed 1,200-second pilot through SSM with a separate non-boot-enabled systemd
service capped at 25 minutes. It checks fresh source-processing reports and the
uploaded checkpoint hash, then stops the instance and verifies stopped state.
Temporary cutoff resources are removed only when no running worker depends on them.
If CloudShell is closed or disconnects, the independent cutoff remains the fallback;
reopen the console to verify the stopped state, never assume success.

This is a real, owner-authorized live operation: EC2/IPv4, retained storage, API
requests and notifications consume credits or incur charges. It creates no EC2
instance, replaces no stack, changes no AWS plan and formats/deletes no data.
The single metadata lead is not guaranteed to contain qualifying downloadable
evidence. Zero documents or partial/error output is reported as requiring review,
not mining success. No paid PACER or LLM calls are made.

## Important: not recurring mining yet

All overnight schedules remain disabled. The recorded deployment has unresolved
Lambda controller concurrency and only pilot retention approval. This launcher
deliberately does not remove those safeguards or assert that overnight mining is live.
After the pilot's results are available, resolve the controller and recurring
operation settings separately. Ordinary mining will use role credentials and will
not require personal reauthentication.

The launcher and embedded host payload parse successfully, and seven offline
safety tests pass. It has not been run against live AWS by this preparation session.
