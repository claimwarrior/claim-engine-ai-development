# Bulk discovery and continuous acquisition readiness

This change is staged code, not an activation of the deployed worker. The existing
overnight schedules and its pinned release are unchanged. No new acquisition counts
are claimed by offline tests.

## Implemented

- Resumable public CourtListener docket snapshot download, pinned to URL, size,
  ETag and a computed SHA-256; interrupted prefixes are retained. No API token is
  sent. The downloader rejects redirects, changed objects and incorrect ranges.
- Streaming compressed CSV ingestion into an indexed SQLite candidate pool.
  Checkpoints commit with candidate inserts; restarting preserves deduplication.
  Metadata leads are not accepted cases or verified document availability.
- Replenishment of the existing worker queue in bounded batches without reopening
  previously processed candidates or resetting request history.
- Explicitly enabled continuous supervisor with bounded child cycles, exclusive
  supervisor lock, storage checks, durable retry waits and idle heartbeats.
- Request allocations capped at 16/minute, 200/hour and 900/rolling day, further
  reduced by configured and verified limits. Existing pilot defaults stay intact.
  Shared-account usage is cached for at most 60 seconds; server Retry-After takes
  precedence. Quota exhaustion waits and rechecks automatically without clearing
  the durable ledger or assuming a midnight reset.

## Validation

`python3 -m unittest discover -s tests -v`: 89 tests pass, including download
resumption, interrupted ingestion, deduplication, quota recovery and existing
evidence-gate regressions. These are offline checks, not a production soak test.

## Remaining release work

The deployed host must receive a pinned release, a verified snapshot selection,
candidate pool and explicit continuous configuration. Controller schedules and
shutdown policy must be reconciled with continuous operation before activation;
the nightly stop must not fight a continuous service. Run a bounded integration
pilot and verify heartbeat, counts, recovery and alerts first. Storage and existing
download allowances remain constraints; no budget increase is implied.

No Claude analysis adapter is included. An Anthropic key is still unavailable,
and the separately authorized $50/month analysis limit is not implemented here.

## The 100,000-case constraint

Bulk docket discovery avoids REST discovery calls but does not itself provide the
per-docket document manifest. The current REST resolver still spends requests on
document listings. A faster 100,000-case route requires validated document-index
access, such as Free Law Project database replication, or measured coverage of
the official RECAP Internet Archive mirror. Neither access nor coverage has been
verified here. Replication requires an arrangement with Free Law Project; do not
assume free access, a delivery date, or sufficient qualifying cases.

Keep separate counts for metadata leads, resolved dockets, downloaded documents,
fully read documents and accepted cases. Historical small-sample conversion rates
are not a forecast for a 100,000-case corpus.
