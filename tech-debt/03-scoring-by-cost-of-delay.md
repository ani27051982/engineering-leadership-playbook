<!--
Guide: ranking tech debt against roadmap work with cost of delay and CD3.
Author: Animesh Kumar Dubey
-->

# Scoring by cost of delay

Author: Animesh Kumar Dubey

Teams lose prioritisation arguments about debt because they argue in a different unit from everyone else. Product work is discussed in revenue, customers and deadlines; debt is discussed in "it's really bad". Cost of delay puts both in the same unit: money lost per week of not doing the thing. Divide by duration and you get CD3 (cost of delay divided by duration), which ranks work so that the total cost of waiting is lowest.

## The formula

```text
cost of delay per week = engineer-hours lost per week x loaded hourly cost
                       + expected incident cost per week
                       + risk cost per week

CD3 = cost of delay per week / duration in weeks
```

Work with the highest CD3 first.

### Why divide by duration

Two items, A and B:

| Item | Cost of delay / week | Duration | CD3 |
|---|---|---|---|
| A | 2,000 | 8 weeks | 250 |
| B | 1,000 | 1 week | 1,000 |

Doing A first: B waits 8 weeks, costing 8,000; A waits 0. Total delay cost 8,000. Doing B first: A waits 1 week, costing 2,000. Total 2,000. CD3 tells you to do B first, which saves 6,000 even though A "costs more". Short, valuable items go first.

## Estimating each input

### Engineer-hours lost

| Source | Reliability | Notes |
|---|---|---|
| Time diary, two weeks | Good | Engineers log time on the debt's symptoms; repeat yearly |
| Tickets labelled `toil` with time spent | Fair | Undercounts interruptions |
| CI data (retries, waiting time) | Good for test debt | 22% retried runs x 14 minutes x 350 runs a week is about 18 hours |
| Asking people | Poor | People underestimate repeated small costs |

Multiply by a loaded hourly cost agreed with Finance (salary, benefits, overhead). The Payouts example uses 95.

### Expected incident cost

Agree a cost per incident by severity once, using a few real postmortems: engineer-hours in the incident and its follow-up, customer credits, support time, and lost transactions. Then:

```text
incident cost per week = incidents per year x cost per incident / 52
```

Use the incident history where the debt was a contributing factor. INC-3104 had five contributing factors; split the cost evenly between them unless one clearly dominates.

### Risk cost

For lottery-profile debt (rare but large):

```text
risk cost per week = likelihood per year x impact / 52
```

Likelihood is a judgement. Write down the reasoning: "v1 lacks idempotency; we see about 40 timeout-then-retry sequences a day on v1; about one a year leads to a duplicate payout that is not caught before settlement". Revisit it when evidence changes.

### Duration

Elapsed weeks for the people who would do the work, including review, rollout and clean-up. A migration that is "two weeks of coding" is often eight weeks of elapsed time once every consumer has moved.

## Worked example

From the [Payouts register](examples/debt-register-payouts.md), hourly cost 95, SEV2 cost 35,000:

| Item | Hours lost / week | Incident cost / week | Risk cost / week | CoD / week | Weeks | CD3 | Rank |
|---|---|---|---|---|---|---|---|
| TD-05 Flaky tests | 18 x 95 = 1,710 | 0 | 0 | 1,710 | 3 | 570 | 1 |
| TD-03 Manual bank returns | 14 x 95 = 1,330 | 0 | 2 x 20,000 / 52 = 769 | 2,099 | 4 | 525 | 2 |
| TD-06 Config skips canary | 0 | 2 x 35,000 / 52 = 1,346 | 0 | 1,346 | 6 | 224 | 3 |
| TD-04 Payout API v1 | 6 x 95 = 570 | 0 | 60,000 / 52 = 1,154 | 1,724 | 10 | 172 | 4 |
| TD-08 Hand-rolled flags | 3 x 95 = 285 | 0 | 0 | 285 | 5 | 57 | 5 |
| TD-07 PostgreSQL 14 end of support | 0 | 0 | 0 until the date | fixed date | 5 | n/a | By date |

TD-04 has a high cost of delay but ranks fourth because it takes ten weeks. That is the right answer for scheduling order, and a reason to split it: the SDK release (2 weeks, removes most risk for 31 marketplaces) has a much higher CD3 than the long tail.

## Splitting to raise CD3

Large debt items rank low because of their duration. Split them so the first slice delivers most of the value:

| Original | Slice | Value captured | Weeks | CD3 |
|---|---|---|---|---|
| TD-04 whole migration | SDK v5 with automatic idempotency keys | about 70% of v1 traffic can move | 2 | about 600 |
| | Assisted migration of custom clients | about 20% | 4 | about 86 |
| | File adapter and internal jobs | about 10% | 4 | about 43 |

The same idea, migrating in slices with value at each step, is behind the [strangler fig](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/strangler-fig) pattern.

## Ranking debt against roadmap work

Product managers can estimate cost of delay for features too: revenue per week from a launch, churn avoided, a contractual deadline. Once both are in CD3, one ranked list is possible. In practice:

- Use the same hourly cost and incident cost figures across the organisation.
- Accept that feature estimates are as rough as debt estimates.
- Look for order-of-magnitude differences; treat anything within 30% as a tie and decide on other grounds.

## Limits

| Limit | Mitigation |
|---|---|
| Numbers look more precise than they are | Compare at two significant figures; show ranges for risk items |
| Risk estimates are judgement | Write down the reasoning; revisit after incidents |
| Morale and hiring effects are hard to price | Note them beside the number; do not invent a figure |
| Fixed-date items have zero CoD until the date | Schedule them backwards from the date, outside the CD3 ranking |
| Dependencies between items | Rank the enabling item with the combined value |

## Checklist

- [ ] Hourly cost and incident cost per severity agreed with Finance and reused.
- [ ] Each item's inputs and reasoning written down.
- [ ] CD3 computed; fixed-date items scheduled by date.
- [ ] Long items split so the first slice carries most of the value.
- [ ] Ties within 30% decided on profile, risk or availability, not on decimal places.

Next: [getting time on the roadmap](04-getting-time-on-the-roadmap.md).
