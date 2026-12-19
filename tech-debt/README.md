<!--
Section index: kinds of tech debt, the debt register, cost of delay, roadmap time, migrations and deprecations.
Author: Animesh Kumar Dubey
-->

# Tech debt

Author: Animesh Kumar Dubey

How to turn "we should really fix this" into a ranked list with numbers, get time for it on the roadmap, and finish the migrations that pay it down. The examples follow the fictional Payouts team at Northwind Ledger, whose register includes items found in the INC-3104 postmortem.

## Guides

| # | Guide | What it gives you |
|---|---|---|
| 01 | [Kinds of tech debt](01-kinds-of-tech-debt.md) | Debt versus preference, eight kinds with how each charges interest, and four interest profiles |
| 02 | [The debt register](02-the-debt-register.md) | Columns, sources, estimating without false precision, the monthly review and the leadership roll-up |
| 03 | [Scoring by cost of delay](03-scoring-by-cost-of-delay.md) | The cost-of-delay formula, why CD3 divides by duration, a worked ranking, and splitting large items |
| 04 | [Getting time on the roadmap](04-getting-time-on-the-roadmap.md) | Allocation models, a one-page case for planning, and protecting the time once agreed |
| 05 | [Migration and deprecation playbooks](05-migrations-and-deprecations.md) | Inventory from evidence, strategies, deprecation stages with brownouts, and the long tail |

## Templates

| Template | Use it for |
|---|---|
| [debt-register](templates/debt-register.md) | A team's scored list of debt |
| [migration-plan](templates/migration-plan.md) | Moving every consumer from an old system to a new one |
| [deprecation-notice](templates/deprecation-notice.md) | Telling consumers what is retired, when, and what to do |

## Worked examples

| Example | Template |
|---|---|
| [Payouts team debt register](examples/debt-register-payouts.md) | debt-register |
| [Payout API v1 to v2 migration plan](examples/migration-plan-payout-api-v2.md) | migration-plan |
| [Payout API v1 deprecation notice](examples/deprecation-notice-payout-api-v1.md) | deprecation-notice |

## The loop

```mermaid
flowchart LR
    S[Postmortems, on-call,<br/>design reviews, scans] --> R[Register]
    R --> C[Score: CD3]
    C --> P[Roadmap time]
    P --> M[Migration or fix]
    M --> O[Retired with<br/>measured outcome]
    O --> P
```
