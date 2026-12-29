<!--
Worked example of a filled design review checklist, for the LLM gateway design doc.
Author: Animesh Kumar Dubey
template: design-review-checklist
Fictional: the company, people and findings are invented for teaching.
-->

# Design review: one gateway for every call to a language model

## Review details

| Field | Value |
|---|---|
| Design doc | [LLM gateway design doc](llm-gateway.md) |
| Reviewer | M. Lindqvist (security), with D. Achterberg (privacy) |
| Date | 11 April |
| Time spent | 75 minutes |

## Security

| Check | Answer | Note |
|---|---|---|
| New entry points (APIs, queues, webhooks) are authenticated and authorised | Yes | Workload identity; a call without one is refused |
| Secrets come from the secret store, are rotated, and never reach logs | No | Rotation is not described. Condition 1 |
| Input from users, partners and models is validated at the boundary | Yes | Model output is treated as untrusted text by every caller; the doc says so |
| The blast radius of a stolen credential is stated and limited | No | A stolen gateway token could spend any team's budget. Condition 2 |
| Dependencies and vendors went through the security review | Yes | Both providers reviewed in Q1 |

## Privacy

| Check | Answer | Note |
|---|---|---|
| Personal data fields are listed, with their classification | Yes | Table in Context |
| Data is minimised: nothing is stored "in case we need it" | No | Open question on retention must be closed before launch. Condition 3 |
| Retention and deletion periods are stated and automated | No | Same as above |
| Data leaving the region or going to a third party is listed and approved | Yes | Invoicing exemption reviewed by Legal |

## Cost

| Check | Answer | Note |
|---|---|---|
| Run cost per month is estimated at today's load and at 3x | Yes | 1,200 today, about 2,400 at 3x |
| Cost scales with a business metric we can forecast | Yes | Tokens per support conversation and per invoice |
| There is a budget alert and a named owner | Yes | Per team, alert at 80%, hard stop at 100% |
| Build cost (engineer-weeks) is in the doc | Yes | 14 |

## Operability

| Check | Answer | Note |
|---|---|---|
| SLOs are defined and dashboards exist before launch | Yes | 99.9% availability of the gateway itself, 25 ms added p99 |
| Alerts page on symptoms, with a runbook link each | Yes | Runbooks drafted |
| The on-call team has reviewed the design | Yes | T. Brandt |
| Rollback is tested and takes less than 15 minutes | Yes | Config change per team until week 10 (Invoicing: week 12) |
| Failure of each dependency is described (timeouts, retries, fallbacks) | Yes | Circuit breaker and retry budget per provider |

## Verdict

Approve with conditions:

1. Provider keys rotate every 30 days automatically, and rotation is tested in staging before week 6. Owner: A. Varga. Due: 20 May.
2. Gateway tokens are scoped to one use case, so a stolen token can spend only that use case's budget. Owner: A. Varga. Due: before week 7.
3. Retention for stored prompts is decided and automated before the first team with personal data moves (week 9). Owner: D. Achterberg. Due: 17 April.
