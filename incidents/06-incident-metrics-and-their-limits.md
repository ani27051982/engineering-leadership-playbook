<!--
Guide: what to measure about incidents and delivery (MTTA, MTTR, DORA), how to compute it, and where the numbers mislead.
Author: Animesh Kumar Dubey
-->

# Incident metrics and their limits

Author: Animesh Kumar Dubey

Incident metrics are useful for spotting trends and dangerous as targets. Mean time to recovery falls nicely when teams declare more small incidents; change failure rate falls when teams deploy less. This guide defines the common metrics precisely, shows how to compute them from the [timeline's key timestamps](03-status-updates-and-timelines.md), and lists the ways each one misleads.

## Definitions

All durations come from the six timestamps recorded in every timeline.

```mermaid
flowchart LR
    A[Impact started] -->|time to detect| B[Detected]
    B -->|time to acknowledge| C[Acknowledged]
    C --> D[Declared]
    D --> E[Mitigated]
    E --> F[Resolved]
    A -.->|time to mitigate| E
    A -.->|time to resolve| F
```

| Metric | From | To | INC-3104 |
|---|---|---|---|
| Time to detect (TTD) | Impact started | Detected (first alert or report) | 15 minutes (customer), 19 minutes (alert) |
| Time to acknowledge (TTA) | Alert fired | On-call acknowledged | 2 minutes |
| Time to mitigate (TTM) | Impact started | Mitigated | 94 minutes |
| Time to resolve | Impact started | Resolved | 136 minutes |

**MTTA** and **MTTR** are these durations averaged over a period. "MTTR" is used for four different things (repair, recovery, restore, resolve); write down which end point you use and stick to it. This playbook uses **time to mitigate**, because that is when customers stop being hurt.

### Use medians and percentiles, not means

Incident durations are heavily skewed: most incidents are short and a few are very long. In a quarter with nine incidents that usually take an hour, one 9-hour incident nearly doubles the mean, from 60 to 113 minutes. Report the median and the 90th percentile, and the count, side by side.

| Quarter | SEV1 + SEV2 count | Median TTM | p90 TTM | Mean TTM |
|---|---|---|---|---|
| Q1 | 7 | 58 min | 3 h 10 min | 1 h 41 min |
| Q2 | 6 | 64 min | 2 h 05 min | 1 h 12 min |
| Q3 | 9 | 49 min | 9 h 30 min | 2 h 22 min |
| Q4 | 5 | 71 min | 1 h 50 min | 1 h 15 min |

Q3's mean suggests things got worse; the median says the typical incident got shorter, and one long incident (a data repair) pulled the mean up. Both stories are true. Look at the p90 incident individually instead of averaging it away.

## DORA metrics

The delivery metrics from the [DORA research programme](https://dora.dev/guides/dora-metrics/) (DevOps Research and Assessment) connect incidents with how a team ships. There were four for years; the current list has five. Recovery time was called "time to restore service" until 2023, when it was narrowed to failures caused by a change, and rework rate was added in 2024.

| Metric | Definition used here | How to compute it |
|---|---|---|
| Deployment frequency | Production deploys per service per week | Count from the deploy pipeline, config deploys included |
| Lead time for changes | Commit merged to running in production, median | Pipeline timestamps |
| Change failure rate | Share of deploys that cause a SEV1 to SEV3 or need a rollback or hotfix | Deploys named in an incident's contributing factors, rolled back or followed by a hotfix, divided by all deploys |
| Failed deployment recovery time | Impact started to mitigated, median, for change-caused incidents | Timeline timestamps |
| Deployment rework rate | Share of deploys that were unplanned and made because of an incident in production | Deploys tagged with an incident ID, divided by all deploys |

INC-3104 shows the bookkeeping problem: the config change did not appear in the deploy pipeline, so it was invisible to both deployment frequency and change failure rate. Count every kind of change, or the metrics flatter you.

## The limits

| Metric | How it misleads | What to do |
|---|---|---|
| MTTR / TTM | Falls when teams declare more small incidents; rises when teams get better at catching subtle ones | Report counts by severity alongside; never set a team target on it |
| MTTA | Easy to game by acknowledging and then doing nothing | Pair with time from acknowledge to declare |
| Incident count | Falls when people stop declaring | Celebrate declarations; watch for customer-reported incidents rising |
| Change failure rate | Falls when teams deploy less often, in bigger batches | Always read with deployment frequency |
| Lead time | Falls when tests are skipped | Read with change failure rate |
| Any metric as a target | Goodhart's law: it stops measuring what you wanted | Use for trends and questions, not for performance reviews |

Small numbers are noisy. With five SEV1s a year, a change from 4 to 6 is not a trend. Use quarters or rolling 12 months, and read the incidents themselves.

## Better signals to add

- **Share detected by our own monitoring** rather than by customers. Target above 80%. INC-3104 was detected by a customer first.
- **Error budget spent per quarter**, per service. It ties incidents to the SLO and to the reliability-budget rule in [guide 05](05-action-items-to-done.md).
- **Repeat incidents**: same contributing factor within 12 months.
- **Pages per on-call week** and **share actionable**, from [guide 02](02-on-call-and-runbooks.md); a proxy for how sustainable the system is to run.
- **Postmortem action items closed on time**, from [guide 05](05-action-items-to-done.md).

## A quarterly reliability review

One page per quarter, discussed for 30 minutes:

1. Counts by severity and the share detected by monitoring.
2. Median and p90 time to mitigate, with the p90 incidents named.
3. DORA metrics per team, read in pairs.
4. Error budget spent per service, and services out of budget.
5. Repeat incidents and action item completion.
6. Three decisions: what we will change next quarter.

The [latency percentiles and capacity planning](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/latency-percentiles-capacity-planning) lesson in engineering-tutorials explains why percentiles beat means for service latency too; the same reasoning applies to incident durations.

## Checklist

- [ ] One written definition for each metric, including which end point "MTTR" uses.
- [ ] Medians and p90 reported with counts; means only alongside.
- [ ] Every kind of change (code, config, infrastructure, feature flags) counted in the deploy data.
- [ ] Metrics read in pairs, never one alone.
- [ ] No metric used as an individual or team performance target.
- [ ] Quarterly review ends with decisions, not just charts.
