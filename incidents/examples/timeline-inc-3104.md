<!--
Worked example of a scribe's incident timeline: INC-3104.
Author: Animesh Kumar Dubey
template: incident-timeline
Fictional: the company, people, systems and numbers are invented for teaching.
-->

# Timeline: INC-3104

## Incident

| Field | Value |
|---|---|
| Title | Payout API returns 503 in eu-west |
| Severity | SEV2 from 09:29; considered SEV1 at 09:58, kept at SEV2 because no money was lost and more than half of the calls still worked |
| Channel | #inc-3104-payout-api-503 |
| Bridge | Standing incident bridge, room 2 |

## Roles

| Role | Person | From (UTC) | Handed over to |
|---|---|---|---|
| Incident commander | P. Nakamura | 09:29 | |
| Comms lead | A. Brennan | 09:33 | |
| Scribe | J. Wójcik | 09:33 | |
| Subject experts | L. Haddad (payouts), F. Adeyemi (database), S. Ruiz (observability) | 09:35 | |

## Timeline

All times UTC.

| Time | Event | Who | Evidence |
|---|---|---|---|
| 09:02 | Config change deployed to all 10 payout pods: batch concurrency 8 to 32 | Config pipeline | Config repository commit, deploy log |
| 09:04 | API p99 latency rises from 180 ms to 30 s; error rate starts climbing | Monitoring | Payout API latency panel |
| 09:19 | Support ticket from a marketplace: "payouts API timing out" | Support | Support ticket |
| 09:23 | Alert "payout API 5xx above 5% for 15 minutes" pages the payouts on-call | Alerting | Alert history |
| 09:25 | On-call acknowledges | L. Haddad | Pager log |
| 09:29 | **Decision**: declare SEV2; P. Nakamura is incident commander | P. Nakamura | Channel message |
| 09:33 | Comms lead and scribe assigned | P. Nakamura | Channel message |
| 09:41 | First status update posted | A. Brennan | Status update 1 |
| 09:49 | Runbook dashboard link returns "not found"; responders build queries by hand | S. Ruiz | Screenshot in channel |
| 09:51 | **Hypothesis**: database primary overloaded | F. Adeyemi | Database overview panel |
| 09:58 | Severity reviewed; kept at SEV2 (delays, no loss) | P. Nakamura | Channel message |
| 10:04 | Database CPU 41%, no lock waits; hypothesis ruled out | F. Adeyemi | Database overview panel |
| 10:09 | Pool wait time found: 28 s; all connections held by batch workers | S. Ruiz | Pooler panel on renamed dashboard |
| 10:11 | **Hypothesis**: batch workers starving API; config change at 09:02 found in config pipeline log | L. Haddad | Config deploy log |
| 10:14 | **Decision**: roll back the config and pause batch workers | P. Nakamura | Channel message |
| 10:17 | Config rollback deployed | L. Haddad | Deploy log |
| 10:21 | Batch workers paused with the database flag | F. Adeyemi | Flag audit log |
| 10:38 | API error rate falls below 0.1%; mitigated | P. Nakamura | Error rate panel |
| 10:40 | Batch workers resumed at concurrency 8 to drain backlog | L. Haddad | Worker logs |
| 11:20 | Backlog drained; all scheduled payouts sent; resolved | L. Haddad | Payout queue depth panel |
| 11:24 | Final status update posted | A. Brennan | Status update 5 |

## Key timestamps

| Milestone | Time (UTC) |
|---|---|
| Impact started | 09:04 |
| Detected (first alert or report) | 09:19 (customer); 09:23 (alert) |
| Acknowledged | 09:25 |
| Incident declared | 09:29 |
| Mitigated (impact stopped) | 10:38 |
| Resolved (back to normal, no follow-up risk) | 11:20 |
