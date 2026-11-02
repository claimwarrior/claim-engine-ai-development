# AWS Free plan review — 2026-10-22 (client date)

Current status update (October 23, 2026 client date): the owner verified PAID/ACTIVE
and $100 credits in CloudShell. Terminal STS confirmed the same account. No plan
upgrade was performed by this deployment. See [live pilot status](../docs/LIVE_PILOT_STATUS.md).
The Free-plan analysis below is historical.

The user's stated account status is Free plan, $100 credits and no payment card. STS identity was verified earlier in this session, but STS does not reveal billing plan, credit balance or product entitlements. A read-only `freetier get-account-plan-state --profile claim-engine` attempt failed through the configured proxy; no upgrade or paid-only activation was attempted. Therefore the exact account's availability is **not certified**.

AWS's current FAQ explicitly says most new signups do not require a payment method, with exceptions for identity verification. Older cached FAQ/support pages still say cards are required. Use the current October 2026 signup guidance and the account's own plan state, not those older assumptions.

| Component | Published support / review disposition | Upgrade implication |
|---|---|---|
| EC2 t3.small | Explicitly listed among eligible newer-account shapes. Default review template candidate; benchmark pending. | No upgrade established as necessary; verify account/region/AMI availability. |
| Original EC2 t3.large | Not in published newer-account eligibility list. Excluded from template. | Treat original size as requiring Paid-plan eligibility/upgrade review; do not try launching to test. |
| gp3 EBS and S3 | gp3 listed eligible; S3 explicitly available on both plans. Usage consumes credits beyond any applicable free allowance. | No published upgrade requirement for this basic configuration; exact account access unverified. |
| IAM, Lambda, Scheduler, CloudWatch, SNS, SQS, SSM basic administration | Standard low-volume/always-free or credit-eligible offerings exist; exact plan/product-feature entitlement not read. | Do not claim account support from pricing alone. Verify read-only/console availability; if marked Paid-only, stop and seek approval or revise design. |
| Secrets Manager | AWS specifically identifies it as eligible for new Free Tier credits. One secret only. | Credit eligibility is supported; actual account authorization/feature access remains unverified. |
| Fargate alternative | Metered service; absence of an always-free compute allowance does not itself prove a Paid-plan requirement. Not provisioned in this design. | Exact account eligibility unresolved; no upgrade claimed merely because it costs credits. |
| Continued use after credit exhaustion or plan expiry | Free-plan access ends at six months or exhausted credits, whichever comes first. | Paid upgrade required for continued operation, subject to AWS verification/payment requirements. |

No payment card is not evidence that all services are blocked. Conversely, a $100 credit balance is not evidence that every service/instance type is accessible. Do not enroll in Organizations, Control Tower, paid support or other plan-changing services to investigate this.

At the planning estimate of $17–20/month, $100 might cover approximately five months of this worker alone, not a guaranteed runtime: other usage, tax applicability, actual credits/expiration, storage growth and regional rates matter. The controller's conservative $40 operating allocation is separate from AWS credits. Pending source retention means shutdown does not eliminate storage consumption.

Read-only verification still required before deployment:
- `aws freetier get-account-plan-state --profile claim-engine --region us-east-1`: FREE/PAID, ACTIVE state, remaining credits, expiration (if available for this signup cohort).
- Regional EC2 DescribeInstanceTypes with `free-tier-eligible=true` and DescribeImages for selected AMI eligibility; no RunInstances calls.
- AWS console service-access indicators and credit eligible-service terms; do not create resources merely to test access.
- A current Ohio price estimate, including IPv4, retained EBS/S3 versions, logs, Lambda/control calls and secret storage.

Sources consulted:
- Current FAQ and no-card signup guidance: https://aws.amazon.com/free/free-tier-faqs/?c=hp2&p=ft&z=6
- Free-plan lifecycle and explicit S3/EC2 availability: https://aws.amazon.com/free/
- Eligible EC2 shapes and EBS types: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html
- Account-plan API: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_freetier_GetAccountPlanState.html
- Secrets Manager credits: https://aws.amazon.com/secrets-manager/pricing/
- SSM credit guidance: https://aws.amazon.com/about-aws/whats-new/2025/08/aws-systems-manager-automation-enhances-runbook/

No AWS account plan was changed; no payment method was added.
