<!--
Guide: designing a sustainable on-call rotation and writing runbooks that work at 03:00.
Author: Animesh Kumar Dubey
-->

# On-call and runbooks

Author: Animesh Kumar Dubey

On-call is where a team's engineering choices come back as sleep. A healthy rotation pages rarely, for things that matter, and gives the person paged a runbook that turns a confusing alert into three commands. This guide covers rotation design, alert hygiene and the [runbook template](templates/runbook.md), with a [worked runbook](examples/runbook-payout-pool-saturation.md) written after INC-3104.

## Rotation design

| Decision | Recommendation | Why |
|---|---|---|
| Rotation size | 6 to 8 engineers per rotation | Fewer means on-call more than one week in six, which burns people out; more means people forget the system between shifts |
| Shift length | One week, handed over on a weekday morning | Weekend handovers lose context |
| Primary and secondary | Always both; secondary is paged if primary does not acknowledge in 5 minutes | One person is a single point of failure |
| Follow the sun | Only with at least 3 engineers per time zone per rotation | Otherwise one region carries the nights anyway |
| Who is on call | The team that owns the code | Ownership without on-call produces services nobody wants to be paged for |
| Compensation | Paid or time off in lieu, stated in writing | Unpaid on-call is a retention problem that shows up a year later |

New engineers shadow one full shift, then reverse-shadow one (they are primary, an experienced engineer is secondary and watches), before going on the rotation alone.

## Alert hygiene

Every page should be **urgent, actionable and real**. Measure it:

| Metric | Healthy | Action if worse |
|---|---|---|
| Pages per on-call week | 2 or fewer outside working hours | Review every alert that fired in the last month; delete or demote |
| Share of pages that needed action | 80% or more | Alerts that needed no action become tickets or are deleted |
| Pages without a runbook link | 0 | Block new alerts without a runbook in review |
| Night pages per engineer per month | 1 or fewer | Treat as an incident in itself; fix in the next sprint |

Page on **symptoms** (customers see errors, latency, delays) rather than **causes** (CPU high, one pod restarted). Cause alerts belong on dashboards or as tickets. A good pattern for availability is a multi-window burn-rate alert: page when 2% of the 30-day error budget is spent in 1 hour, ticket when 10% is spent in 3 days. In INC-3104 a burn-rate alert would have fired 14 minutes earlier than the fixed-threshold alert did.

## Handover

Every handover, in writing, in the team channel:

- Incidents and pages this week, with links.
- Anything still degraded or being watched.
- Changes planned for next week that touch production.
- Alerts that misbehaved and the tickets raised.

Ten minutes, every week. It is also the cheapest source of data for the on-call health review.

## Runbooks

A runbook is for the person who was asleep 4 minutes ago and has never seen this alert. It is not architecture documentation.

### The structure

| Section | What goes in it | Test |
|---|---|---|
| Alert | The exact name, query, threshold and window, and why that threshold | Can the reader tell if this is a false positive? |
| Impact | What customers see; when to declare an incident and at which severity | Can the reader decide in one minute whether to wake someone? |
| Diagnose | Numbered checks with the exact query or command and what a bad result looks like | Can someone new follow it without asking? |
| Mitigate | Safe first steps that stop the impact, each with how long it takes and how to undo it | Is every step reversible, or marked if not? |
| Escalate | When, who, how | Is there a name or a pager service, not "the database team"? |
| Verify | The graph or query that proves impact stopped, and how long to watch | Will the reader know when to go back to bed? |

### Mitigate before you diagnose

The runbook's job is to stop the impact, not to find the root cause. Order mitigation steps by safety: rolling back a recent change, shifting traffic, pausing batch work and turning off a non-essential feature come before restarting databases or scaling down anything. The failure-mode lessons in engineering-tutorials, such as [graceful degradation](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/graceful-degradation) and [load shedding](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/load-shedding), are a good source of mitigation levers to build in before you need them.

### Keep runbooks true

- **Link from the alert.** The alert's description holds the runbook link; nobody should search a wiki at 03:00.
- **Test them.** A runbook not used or rehearsed in 6 months is assumed wrong. Game days run the runbook as written, by someone who did not write it.
- **Check links nightly.** INC-3104 lost 20 minutes to a renamed dashboard. A nightly job that requests every link in every runbook is an afternoon's work.
- **Update in the postmortem.** Every postmortem asks: did the runbook help, and what changes?

```mermaid
flowchart LR
    A[Alert fires] --> B[Runbook linked<br/>from the alert]
    B --> C[Mitigate]
    C --> D[Verify]
    D --> E[Postmortem or ticket]
    E -->|runbook changes| B
    F[Quarterly game day] -->|runbook tested| B
```

## On-call health review

Once a month, 30 minutes, run by the team's engineering manager:

1. Pages last month: count, outside working hours, share actionable.
2. The noisiest three alerts and what to do with each.
3. Toil: hours spent on manual fixes, and which ones to automate (these become debt register items, see [tech debt guide 02](../tech-debt/02-the-debt-register.md)).
4. How the people on call feel, asked privately beforehand.

## Checklist

- [ ] Rotation of 6 to 8, with primary and secondary.
- [ ] Shadow and reverse-shadow before the first solo shift.
- [ ] Every paging alert is on a symptom and links a runbook.
- [ ] Pages per week and share actionable tracked monthly.
- [ ] Runbooks follow the template and were tested in the last 6 months.
- [ ] Written handover every week.

Next: [status updates and timelines](03-status-updates-and-timelines.md).
