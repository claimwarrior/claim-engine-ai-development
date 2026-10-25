# Finish activation in authenticated AWS CloudShell

This resumes the existing deployment. It does not rebuild an image, provision a
replacement worker, request AWS authorization codes, print the CourtListener
secret, or rerun completed fixture setup.

## Why another terminal login is not being requested

The managed terminal environment restarted between interactions. The old login
process is absent, while its persistent JSON file still says `waiting`.
Detached processes and open pipes do not survive a replacement execution
environment. A persistent status file is not proof of process liveness, and an
authorization code cannot be redeemed without the original process's PKCE key.
CloudShell avoids that cross-interaction login process entirely: the script uses
the console's existing AWS authentication and requires no chat reply mid-run.

## Run

1. Download `deployment/cloudshell_activate.py` from this branch using GitHub's
   **Download raw file** button. The repository is private; do not make it public.
2. Open AWS CloudShell in `us-east-2` while signed into account `020435124848`.
   Use **Actions → Upload file** to upload `cloudshell_activate.py`.
3. Run in that same CloudShell directory:

   ```bash
   python3 cloudshell_activate.py
   ```

Keep CloudShell open until the command exits (allow about 30 minutes). The script
requires no authorization code or token input. It writes private results and its
resume journal under `./work/claim-engine-activation/`. If CloudShell disconnects,
return to the same directory and rerun the command; it checks existing pilot
evidence and does not automatically restart an ambiguous prior pilot. A separate
cloud stop-only cutoff and the deployed systemd limits remain effective if the
monitoring terminal disappears.

To inspect current state without changing anything:

```bash
python3 cloudshell_activate.py --status-only
```

## Required evidence and activation order

- STS must confirm the exact account, and SNS must confirm the subscription to
  `ceo@claimwarriors.com` on `claim-engine-pilot-alerts`.
- Only the existing worker `i-01ddf80463d9c2964` is used. The pinned installed worker
  file hash, exact secret ARN, initialized data volume and shutdown hook are checked.
  The already deployed quota check obtains the token only through the instance role.
- The existing 1,200-second supervised pilot runs with a fresh 30-minute cloud
  cutoff. All four recurring schedules remain disabled throughout the pilot.
- A passing report must show new downloads and fully read documents, no failures,
  no partial documents, no backlog, and no more than 30 authenticated requests in
  the rolling day. A zero-yield or limited run does not activate schedules.
- The heartbeat must match the report and its counts. The retained checkpoint
  must match both checksums, pass SQLite integrity, and substantiate document counts.
- EC2 must be stopped with `Client.InstanceInitiatedShutdown`, proving an OS-initiated
  shutdown rather than a stop requested by the monitoring script. Existing verified
  shutdown evidence is retained if resuming later configuration work.
- Only then does the script request controller **reserved concurrency 1**. It never
  configures billable provisioned concurrency or upgrades a plan. AWS requires an
  unreserved concurrency pool; the previously observed account quota was 10. If
  AWS rejects this setting, its exact error is reported and schedules stay disabled.
- The script tests that the controller refuses admission while READY is false,
  enables the existing nightly boot service, and stages at most 20 additional
  unverified public metadata leads from the already deployed registry. Private
  retention continues for the explicitly authorized live pilot; nothing is distributed.
- Stop, watchdog and morning-report schedules are enabled before the start schedule.
  The final report records the actual schedule states, heartbeat, counts, controller
  state and shutdown evidence. Metadata leads are not confirmed acquired cases.

Any failed check prints `FAILED CHECK: ...`, saves the precise error and available
actual state, and attempts to disable all four schedules, close controller admission,
throttle the controller and stop the worker. Cleanup failures are recorded separately.
The script never automatically requests a quota increase, changes a payment method,
upgrades the account, or deletes retained source data.

## Current status

This CloudShell runner has been tested offline. It has not been run in the AWS
account. No live pilot completion or new acquisition is claimed by publishing it.
The historical 54 worker tests remain completed preflight evidence, not proof of
real court-document acquisition.

AWS references:
- [CloudShell persistent storage and lifecycle](https://docs.aws.amazon.com/cloudshell/latest/userguide/limits.html)
- [Lambda reserved concurrency requirements](https://docs.aws.amazon.com/lambda/latest/api/API_PutFunctionConcurrency.html)
