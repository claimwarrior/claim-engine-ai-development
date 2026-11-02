# Supervised pilot extension

Owner authorizes a supervised live pilot before enabling overnight schedules.
The optional --supervised-pilot-seconds argument requires a separate
supervised_pilot_approved=true configuration flag, 240..1800 elapsed seconds,
and the existing acquisition, notification, retention, quota, and state gates.
A unique pilot run ID separates reports from scheduled nightly runs.
Without the argument the original overnight window is unchanged.
All four cloud schedules and controller READY remain disabled through preflight.
Pilot source retention is private and approved only for this pilot.
Exact CourtListener secret ARN:
arn:aws:secretsmanager:us-east-2:020435124848:secret:claim-engine/courtlistener-api-token-wTqzLf
Account PAID/ACTIVE and $100 credits are owner-reported from CloudShell.
No plan upgrade or account setting change is authorized by this extension.
