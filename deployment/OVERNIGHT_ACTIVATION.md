# Existing overnight worker activation from authenticated CloudShell

Prerequisite: the successful live pilot report is stored in the existing private
bucket with nonzero downloads/fully-read counts, no failures or backlog, and the
exact patched release identity. This launcher refuses a failed/empty/stale pilot.

Download `deployment/activate-overnight.py`, upload it using CloudShell Actions,
and run the command with the expected account, confirmed alert email and previously
verified filesystem UUID. No personal AWS login flow or token entry is used.

```bash
python3 activate-overnight.py --account ACCOUNT_ID --email ALERT_EMAIL --volume-uuid DATA_UUID --enable-overnight
```

## What activation does

- Verifies existing resources, encrypted volume, SNS subscription and secret metadata;
  it never retrieves the token value in CloudShell, creates an instance or formats data.
- Arms a one-time direct EC2 stop before starting the host for configuration. The
  setup instance is stopped again before recurring starts are enabled.
- Verifies pinned host code and filesystem identity, retains all existing SQLite
  state and quota accounting, and configures the existing eight-hour boot service.
- Seeds 21 archived public metadata leads. These are not 21 new verified cases.
  Existing accepted/rejected work remains in state, so it is not counted twice.
- Uses conservative verified request allocation 4/minute, 20/hour, 30/rolling day,
  with existing storage/runtime/download limits and no paid PACER or LLM calls.
- Installs a controller whose daily start admission is protected by S3's atomic
  conditional write. Fifty concurrent simulated starts produce exactly one start.
  All 31 dates with repeated delivery reserve at most 248 hours in the test.
- Removes the reserved-concurrency setting, including the blocking value zero.
  The existing account concurrency quota remains unchanged. No quota or plan upgrade
  is requested; an actual Lambda stop invocation must succeed before activation.
- Uses a separate role limited to stopping the exact existing instance for the
  06:00 schedule, so that cutoff does not depend on Lambda availability. The
  worker's own runtime limit and the watchdog remain additional protections.
- Enables stop, watchdog and report schedules first; start is enabled last. Reads
  back all schedule states and controller readiness and sends the activation report.

Starts are at 22:00, external stop at 06:00, and morning report at 07:00 in
America/Los_Angeles. A start time already passed when activation finishes is not
replayed. The next scheduled start is the next occurrence of 22:00. Late-delivery
and runtime guards remain in place, including DST handling.

On failure the launcher attempts to disable all four schedules and set READY=false,
stops any setup compute it started, and leaves its independent cutoff armed if stop
cannot be verified. It does not rebuild the deployment. A tagged, stop-only IAM role
can remain available for a retry and has no permissions to launch infrastructure.

## Boundaries

Sources remain private on encrypted EBS, with private S3 checkpoints and no automatic
deletion. Acquisition pauses at disk/quota/capacity limits. Storage can still cost
money while compute is stopped. The monthly allocation is not an account-wide hard
billing ceiling. Long-term archival/deletion and source replication remain separate
decisions; this does not publish or promote source content to production.

The initial metadata queue is finite. Once it is exhausted, reports should show no
new work; a larger discovery source is needed to progress toward 100,000 cases.
Enabled schedules do not prove a completed overnight run: verify its fresh heartbeat,
actual document counts, source citations and morning report after the first night.
There is no cloud Claude API use in this pipeline and no Anthropic charge configured.

The launcher and host payload parse successfully. Offline tests cover simultaneous
start delivery, monthly admission bounds, failed-pilot rejection, schedule request
schema, and rollback after host-connectivity failure. It has not been executed
against live AWS by the preparation session.
