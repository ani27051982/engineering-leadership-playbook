<!--
Worked example of a runbook: payout service connection pool saturation, written after INC-3104.
Author: Animesh Kumar Dubey
template: runbook
Fictional: the company, systems, commands and numbers are invented for teaching.
-->

# Runbook: PayoutPoolWaitHigh

Owner: Payouts team · Last tested: 2 December (game day) · Dashboard: "Payouts / Connection pools"

## Alert

`PayoutPoolWaitHigh` fires when the p95 time an API handler waits for a database connection is above 500 ms for 3 minutes, in any region. Normal p95 wait is under 5 ms. The threshold leaves room for short bursts during deploys (up to 200 ms for under a minute) and is far below the API's 30-second timeout. In INC-3104 the wait jumped to 28 seconds at 09:04; this alert would have fired at about 09:07, 16 minutes before the one we had.

## Impact

API calls slow down and then time out; payout creation and status checks fail for marketplaces in the affected region. If the alert does not clear within 15 minutes, or the payout API error rate passes 1%, declare a SEV2; if month-end payouts are running, declare it at once. If more than half of the calls fail, or a payout may have been sent twice, declare a SEV1.

## Diagnose

1. Open the "Connection pools" dashboard. Check which pool is waiting: `api` or `batch`. Since AI-1 of INC-3104 they are separate; a wait in `api` with `batch` idle points to slow queries, a wait in `batch` only is a batch backlog and not customer-facing.
2. Check recent changes: the deploy timeline now includes config changes. Any change to `payout.batch.concurrency`, `pool.size` or the replica count in the last 2 hours is the first suspect.
3. Check the database: the "Payouts DB" panel shows active connections, lock waits and the slowest queries. Active connections at the pooler limit with low CPU means the pool is held, not that the database is slow.
4. Check retry traffic: the "Requests by attempt number" panel. If attempt 2 and above exceed 10% of traffic, retries are adding load.

## Mitigate

1. If a config change in the last 2 hours touched concurrency or pool size, roll it back: `paysvc config rollback --region <region>` takes about 3 minutes. Undo by re-applying the change.
2. If the `api` pool is saturated by slow queries, enable the read-only fallback for status checks: `paysvc flag set status_reads_from_replica=true --region <region>`. Takes effect in 30 seconds.
3. If batch work is crowding the database, pause it: `paysvc flag set batch_paused=true --region <region>`. Payouts queue up and are not lost. Resume with `batch_paused=false` once the API is healthy, and watch queue depth drain.
4. If none of these work within 15 minutes, escalate.

## Escalate

| When | Who | How |
|---|---|---|
| Not mitigated in 15 minutes | Declare SEV2; page an incident commander | Pager service "incident-commanders" |
| Database itself is slow (CPU above 80%, lock waits) | Database on-call | Pager service "data-platform" |
| Month-end payouts at risk | Payouts engineering manager and Finance operations | Pager service "payouts-escalation" |

## Verify

The `api` pool p95 wait is below 50 ms and the payout API error rate is below 0.1% for 10 minutes. Queue depth on the "Payout queue" panel is falling. If batch was paused, resume it and watch the `api` pool for a further 15 minutes before standing down.
