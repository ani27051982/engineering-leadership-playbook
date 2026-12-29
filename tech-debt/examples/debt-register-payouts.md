<!--
Worked example of a tech debt register: the Payouts team at Northwind Ledger.
Author: Animesh Kumar Dubey
template: debt-register
Fictional: the company, team, systems and figures are invented for teaching.
-->

# Tech debt register: Payouts

## Owner and scope

Payouts team. Covers the payout API (v1 and v2), the payout scheduler, bank connectors and the payout SDK used by other teams. Register owner: L. Haddad (tech lead). Each item has a ticket in the team tracker with the label `tech-debt`; this register is the summary reviewed monthly.

## Scoring

Cost of delay per week = (engineer-hours lost per week x 95) + incident cost per week + risk cost per week. CD3 = cost of delay per week / duration in weeks. Highest CD3 first; fixed-date items are scheduled by date.

| Input | How we estimate it |
|---|---|
| Engineer-hours lost per week | Two-week time diary in September, plus tickets labelled `toil` |
| Loaded hourly cost | 95 per hour (figure from Finance for planning) |
| Incident cost per week | 35,000 per SEV2 (engineer time, customer credits, support), times expected incidents per year, divided by 52 |
| Risk cost per week | Likelihood per year x impact, divided by 52; impact agreed with Finance for money-related risks |

## Register

| ID | Debt | Kind | Interest (symptom) | Cost of delay / week | Duration (weeks) | CD3 | Status | Owner |
|---|---|---|---|---|---|---|---|---|
| TD-05 | Flaky integration test suite: 22% of CI runs are retried | Test debt | 18 hours a week of waiting and re-running | 1,710 | 3 | 570 | In progress | K. Osei |
| TD-03 | Bank return files reconciled by hand | Operational debt (toil) | 14 hours a week of toil; about 2 misapplied returns a year at 20,000 each | 2,099 | 4 | 525 | Scheduled (sprint 24) | F. Adeyemi |
| TD-06 | Config changes skip the canary (INC-3104 AI-5, Platform-owned) | Infrastructure debt | About 2 config-caused SEV2s a year | 1,346 | 6 | 224 | In progress (due 15 December) | A. Varga (Platform) |
| TD-04 | Payout API v1 still used by 38 marketplaces; v1 has no idempotency keys | Architecture debt | 6 hours a week maintaining two paths; about 1 duplicate payout incident a year at 60,000 | 1,724 | 10 | 172 | In progress (see migration plan) | L. Haddad |
| TD-08 | Hand-rolled feature flag store | Code debt | 3 hours a week; flags cannot be audited | 285 | 5 | 57 | Open | Unassigned |
| TD-07 | PostgreSQL 14 reaches end of support on 12 November next year | Dependency debt | None today; extended support would cost 4,000 a month after the date | 0 now; fixed date | 5 | Fixed date | Scheduled to finish by 31 August | F. Adeyemi |

## Retired items

| ID | Debt | Retired on | Outcome measured |
|---|---|---|---|
| TD-01 | API handlers and batch workers shared one connection pool | 30 October | Pool wait p95 at peak down from 40 ms to 3 ms; no pool saturation alerts since; 16 hours a week of manual pool tuning and restarts gone |
| TD-02 | Payout SDK retried without jitter or budget | 2 December | Retry traffic during a provider blip in late November peaked at 8% of requests, inside the 10% budget; in INC-3104 each failed call was retried 3 times. 6 hours a week of support cases about retry errors gone |

## Review log

| Date | Attendees | Changes |
|---|---|---|
| 4 November | L. Haddad, K. Osei, F. Adeyemi, E. Castellanos (EM) | Retired TD-01 with evidence; added TD-06 and TD-07; rescored TD-04 after the v2 adoption numbers; TD-05 moved to In progress |
| 2 December | L. Haddad, K. Osei, F. Adeyemi, E. Castellanos (EM) | Retired TD-02 with evidence; TD-03 scheduled for sprint 24; TD-08 still unowned, raised in quarterly planning |
