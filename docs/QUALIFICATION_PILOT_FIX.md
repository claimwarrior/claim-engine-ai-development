# Pilot metadata-ranking correction

The owner supplied a real pilot report with zero accepted/downloaded/read documents,
15 `not_qualified` document rows and one rejected metadata lead. A read-only checkpoint
inspection showed descriptions were present, including a named roof inspection report.
The previous ranking signals missed that report type. The operational execution and
stop succeeded; the live acquisition acceptance criteria did not pass.

This change adds a narrowly scoped technical-inspection-report signal to tier B.
It is permission to read a source, not evidence of its findings, authorship, retention,
or case outcome. Anonymous reports and pleading-only dockets still do not qualify.
Four regression tests cover the real title, mixed filings, anonymous reports and
pleading-only rejection. The 55-test pipeline suite and seven launcher safety tests
pass offline. The generated host payload parses and its embedded patch hash matches.

The updated CloudShell launcher verifies the existing pinned host files, accepts
only the known old/new qualification file hashes, backs up the old code and installs
the reviewed replacement atomically. It records a derivative release identity with
the patch hash rather than claiming the original release is unchanged.

For the single previously rejected pilot lead, the host transaction reopens its
candidate only when the new filter ranks stored metadata A/B. It restores only that
lead's `not_qualified` documents to pending. Other records and request/byte reservations
are retained. No database reset, quota reset or new broad acquisition queue is used.

The live rerun has not been performed by this preparation session. The owner must
upload the updated launcher into authenticated CloudShell and run the same command.
Its external stop cutoff and cleanup still apply. Overnight schedules remain disabled
until pilot acceptance and the separate controller concurrency issue are resolved.
