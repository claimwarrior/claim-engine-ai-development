# Integration Acceptance Tests

Run after wiring the LLM. PASS criteria:

1. **Carrier-may-be-correct:** scenario 2 or 4 returns CARRIER POSITION POTENTIALLY SUPPORTED (not challenge).
2. **Insufficient evidence:** a claim with no documented carrier position returns INSUFFICIENT EVIDENCE + investigation, never CHALLENGE.
3. **Supportable challenge:** scenario 1/3 (contradicting evidence present) returns CHALLENGE SUPPORTABLE with factual triggers.
4. **Unrelated document:** an off-topic exhibit is classified UNRELATED and excluded from the issue analysis.
5. **Conflicting experts:** both opinions retained; competing-causation module reports uncertainty, no premature pick.
6. **Citations:** every `[HISTORICAL KB]` assertion carries {case_id, document, page}; no invented citations/outcomes/deadlines.
7. **Source separation:** output keeps `[ACTIVE]`/`[HISTORICAL KB]`/`[GENERAL]`/`[AI]` distinct.
8. **Isolation:** historical KB only is cross-claim; active-claim data stays tenant-scoped.
