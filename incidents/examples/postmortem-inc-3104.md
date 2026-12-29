<!--
Worked example of a blameless postmortem: INC-3104, payouts delayed in eu-west.
Author: Animesh Kumar Dubey
template: postmortem
Fictional: the company, people, systems and numbers are invented for teaching.
-->

# Postmortem: INC-3104, payout API returned errors and payouts were delayed in eu-west

| Field | Value |
|---|---|
| Severity | SEV2 (declared 09:29, never raised) |
| Date | 14 October |
| Authors | P. Nakamura (incident commander), L. Haddad (payouts tech lead) |
| Review meeting | 17 October, 45 minutes, 14 attendees |
| Status | Reviewed; 4 of 6 action items closed |

## Summary

For 94 minutes, 38% of calls to the payout API in eu-west failed with 503 errors and scheduled payouts ran up to 128 minutes late. A configuration change raised the number of batch workers per pod from 8 to 32; each worker holds a database connection, so the batch jobs took every connection in the shared pool and API requests waited until they timed out. Client retries without jitter turned each failed call into up to four. We rolled back the configuration and drained the backlog; no payout was lost or duplicated.

## Impact

| Measure | Value |
|---|---|
| Duration of customer impact | 94 minutes (09:04 to 10:38 UTC) |
| Customers or requests affected | 1,140 marketplaces; 212,000 of 558,000 API calls failed (38%) |
| Money or data affected | 41,300 payouts delayed by 20 to 128 minutes; none lost, none duplicated |
| SLO error budget used | 71% of the 30-day budget for payout API availability |
| Support tickets | 63, including 4 from the largest marketplaces |

## Timeline

All times UTC. Full log: [scribe's timeline](timeline-inc-3104.md).

| Time | Event |
|---|---|
| 09:02 | Config change deployed: batch worker concurrency 8 to 32 per pod |
| 09:04 | Connection pool saturated; API p99 latency jumps from 180 ms to 30 s (timeout) |
| 09:19 | First support ticket from a marketplace |
| 09:23 | Alert "payout API 5xx above 5% for 15 minutes" fires |
| 09:29 | SEV2 declared; P. Nakamura incident commander |
| 09:49 | Runbook's dashboard link returns "not found"; responders build queries by hand |
| 09:51 | **Hypothesis** (wrong): database primary is overloaded. CPU is at 41%; ruled out at 10:04 |
| 10:09 | Pool wait time graph found on the renamed dashboard; connections all held by batch workers |
| 10:14 | **Decision**: roll back the config change, pause batch workers |
| 10:38 | API error rate below 0.1%; mitigated |
| 11:20 | Backlog drained by the batch workers, resumed at 10:40 at concurrency 8; resolved |

## Detection

The first signal was a customer ticket at 09:19, 15 minutes after impact began. Our alert fired at 09:23, 19 minutes after impact, because it needs a 5% error rate sustained for 15 minutes. A multi-window burn-rate alert (2% of the monthly budget in 1 hour) would have fired at about 09:09. Nothing alerted on connection pool wait time, which went from 2 ms to 28 seconds at 09:04.

## Response

What helped: the incident had a channel and a commander within 6 minutes of the alert, and a comms lead and scribe 4 minutes later; the first status update went out at 09:41, and further ones about every 30 minutes, twice as often as a SEV2 needs.

What slowed us down:

- The runbook for "payout API errors" linked a dashboard that had been renamed in September; the link returned "not found", and the responders built queries by hand for 20 minutes.
- The config change was not visible in the deploy timeline, because config ships through a different pipeline. Finding the cause took 40 minutes from the declaration (09:29 to 10:09), 13 of them spent on ruling out the database, which looked like the obvious suspect.
- Pausing batch workers needed a database flag that only two people knew about; one was on holiday.

## Contributing factors

1. **One connection pool shared by API and batch work.** Each pod has a pool of 20 connections through the pooler, which allows 200 server connections for the service. API handlers and batch workers draw from the same pool, so the batch side can starve the API side. This was a deliberate simplification when batch volume was a tenth of today's.
2. **The concurrency change looked like routine tuning.** Raising concurrency was tested in staging, where 3 pods and light API traffic left the pool with headroom. Nothing in review connected "32 workers" to "20 connections per pod"; the limit is in a different file.
3. **Config changes skip the canary.** Code goes to one pod for 15 minutes first; config goes to all pods at once. A canary pod would have shown pool waits within 2 minutes.
4. **Client retries multiplied the load.** The payout SDK retries 3 times with a fixed 1-second delay and no jitter, so each failed call became four, synchronised in waves.
5. **The alert was slow and the runbook was stale**, as described under Detection and Response.

None of these alone causes an outage. Together they turned a tuning change into 94 minutes of errors.

## What went well

- No payout was lost or sent twice: on API v2 the idempotency keys and the outbox held under retry pressure.
- Roles were assigned quickly and the comms lead shielded responders from 11 direct messages from account managers.
- Rollback of the config took 3 minutes once decided.

## Where we got lucky

- It was a Tuesday morning in Europe; the same change on the last working day of the month would have delayed month-end payouts for every marketplace.
- Payout API v1, still used by some marketplaces, has no idempotency keys. Its calls timed out waiting for a connection, before anything was written, so the retries did not send payouts twice.
- The engineer who knew the batch pause flag was online.
- The pooler's own limit held; if the database's connection limit had been reached, the ledger would have been affected too.

## Action items

| ID | Action | Type | Priority | Owner | Due | Ticket |
|---|---|---|---|---|---|---|
| AI-1 | Separate connection pools for API handlers and batch workers, with batch capped at 40% of connections | Mitigate | P1 | L. Haddad | 31 October | PAY-4410 (done) |
| AI-2 | CI check that fails when workers per pod exceed the pod's pool size | Prevent | P1 | L. Haddad | 24 October | PAY-4411 (done) |
| AI-3 | Burn-rate alerts (fast and slow windows) on payout API availability, and an alert on pool wait time above 500 ms | Detect | P1 | S. Ruiz | 31 October | OBS-981 (done) |
| AI-4 | Payout SDK retries with exponential backoff, full jitter and a retry budget of 10% | Prevent | P1 | K. Osei | 14 November | SDK-212 (done) |
| AI-5 | Config changes appear in the deploy timeline (live since 28 October) and go through the same one-pod canary as code | Prevent | P2 | A. Varga | 15 December | PLAT-1530 |
| AI-6 | Runbook links checked nightly; batch pause becomes a documented runbook step | Process | P2 | S. Ruiz | 28 November | OBS-990 |

## Lessons

- A pool shared by work of different priorities is a single point of failure; size pools per kind of work. The engineering-tutorials lessons on [bulkheads](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/bulkhead) and [connection pooling](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/connection-pooling) show the failure and the fix.
- Retries without jitter and without a budget turn a partial outage into a full one; see [retry with backoff](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/retry-backoff).
- Config is code. It needs the same review context, canary and deploy timeline. Shared with every team in the engineering review on 21 October.
