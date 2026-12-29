<!--
Guide: keeping a tech debt register that a team actually uses and leadership can read.
Author: Animesh Kumar Dubey
-->

# The debt register

Author: Animesh Kumar Dubey

A debt register is a short, scored list of a team's known debt, owned by the tech lead and reviewed monthly. It replaces the two usual failures: debt that lives only in engineers' heads (and comes out as frustration in retrospectives), and a backlog of 300 tickets labelled `tech-debt` that nobody reads. Template: [debt register](templates/debt-register.md). Worked example: [the Payouts team's register](examples/debt-register-payouts.md).

## What goes in it

Each row is one piece of debt with measurable interest (see [guide 01](01-kinds-of-tech-debt.md)). The columns:

| Column | Rule |
|---|---|
| ID | Stable, never reused (TD-07) |
| Debt | What it is, in one line a product manager can read |
| Kind | Code, architecture, test, dependency, infrastructure, operational, documentation, data |
| Interest (symptom) | What it costs, in hours, incidents or risk, with a number |
| Cost of delay per week | Money per week, computed as in [guide 03](03-scoring-by-cost-of-delay.md) |
| Duration (weeks) | Effort to fix, in elapsed weeks for the people who would do it |
| CD3 | Cost of delay divided by duration; the ranking number |
| Status | Open, Scheduled (with sprint or quarter), In progress, Done |
| Owner | One person, once scheduled |

Keep it to 25 rows at most per team; many teams need only 5 to 15. If there are more, the bottom of the list is not debt you will pay in the next year; archive it and let it come back if its interest grows.

## Where items come from

| Source | How it reaches the register |
|---|---|
| Postmortems | Every contributing factor not fully fixed by a P1 action item is considered for the register |
| On-call health review | Toil hours and noisy alerts from [incident guide 02](../incidents/02-on-call-and-runbooks.md) |
| Design reviews | Deliberate shortcuts accepted in a design doc's Decision section are entered at approval, with the trigger to revisit |
| Dependency scans | Anything with an end-of-support date in the next 18 months |
| Engineers | Anyone can propose an item; the tech lead asks for the interest estimate |
| Metrics | CI retry rate, lead time in a code area, change failure rate by service |

Entering deliberate shortcuts at design time is the cheapest habit in this guide. The ledger design doc's "we give up read-your-own-write on float balances" is not debt; "we will compute balances in batches and revisit if lag exceeds 5 seconds" is a future register item with its trigger already written down.

## Estimating without false precision

The point of the numbers is to rank, not to forecast. Rough is fine; consistent matters more.

- **Engineer-hours lost**: a two-week time diary once a year, plus tickets labelled `toil`. People tend to underestimate small, repeated costs when asked from memory, so prefer the diary.
- **Incident cost**: an agreed figure per SEV level (for example 35,000 per SEV2), times expected incidents a year.
- **Risk**: likelihood per year times impact. Agree impact figures for money-related risks with Finance once, then reuse them.
- **Duration**: elapsed weeks for the people who would do the work, not ideal engineer-days.

Keep the exact result so that totals add up, but compare at two significant figures. A CD3 of 525 against 570 is a tie; decide on the interest profile or the owner's availability.

## The monthly review

Thirty minutes, tech lead and engineering manager, with one or two engineers who rotate.

1. **New items**: check each has interest with a number.
2. **Rescore** items whose inputs changed (usage grew, an incident happened, a date moved closer).
3. **Retire** finished items, with the measured outcome. "Toil down from 14 to 2 hours a week" is the evidence that makes the next request for time easier.
4. **Schedule**: the top items by CD3, plus fixed-date items, go to the next sprint or quarterly planning ([guide 04](04-getting-time-on-the-roadmap.md)).
5. **Log the review** in the register itself.

```mermaid
flowchart LR
    S[Sources:<br/>postmortems, on-call,<br/>design reviews, scans] --> N[New item<br/>with interest]
    N --> R[Monthly review:<br/>score, rank]
    R --> P[Planning:<br/>top CD3 + fixed dates]
    P --> W[Work]
    W --> D[Retired with<br/>measured outcome]
    D -->|evidence for next request| P
    R -->|bottom of list| A[Archive]
```

## Making it readable for leadership

Once a quarter, roll the team registers up into one page for the engineering leadership team:

| Team | Open items | Top item by CD3 | Total cost of delay per week | Retired this quarter | Hours per week recovered |
|---|---|---|---|---|---|
| Payouts | 6 | Flaky integration tests | 7,164 | 2 | 22 |
| Ledger Core | 9 | Snapshot job runs single-threaded | 5,900 | 1 | 6 |
| Platform | 14 | Config changes skip canary | 11,200 | 3 | 31 |

"Total cost of delay per week" is crude but it is in the same unit as everything else the leadership team discusses. Hours recovered is the trend that shows the register is working.

## Failure modes

| Failure | Sign | Fix |
|---|---|---|
| The register becomes a backlog | 80 rows, no scores | Cap at 25; archive the rest |
| Items without interest | "Refactor X" with no symptom | Ask for the number; drop if none |
| Never scheduled | Items stay Open for quarters | Bring the top three to quarterly planning with their CD3 |
| No outcomes recorded | Done items with no evidence | Require a measured outcome to retire |
| One person maintains it alone | Stale for months | Rotate engineers through the monthly review |

## Checklist

- [ ] At most 25 items, each with numeric interest.
- [ ] CD3 computed consistently for every item.
- [ ] Fixed-date items marked and scheduled backwards from the date.
- [ ] Monthly review on the calendar, logged in the register.
- [ ] Retired items have a measured outcome.
- [ ] Quarterly roll-up shared with leadership.

Next: [scoring by cost of delay](03-scoring-by-cost-of-delay.md).
