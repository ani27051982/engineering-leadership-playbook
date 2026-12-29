<!--
Guide: telling kinds of technical debt apart, and recognising which ones are worth paying down.
Author: Animesh Kumar Dubey
-->

# Kinds of tech debt

Author: Animesh Kumar Dubey

"Tech debt" has come to mean anything engineers would like to fix, which makes it impossible to prioritise against anything a customer would notice. The metaphor is useful only if you keep its two halves: the **principal** (what it costs to fix) and the **interest** (what it costs you every week you do not). This guide names the kinds of debt, how each one charges interest, and which ones are usually worth paying down.

## Debt versus things that are not debt

| It is debt | It is not debt |
|---|---|
| A shortcut that makes future change or operation more expensive, and costs something measurable while it stays | Code you would write differently today but that costs nothing to keep |
| A dependency or platform past its supported life | A technology you dislike |
| Missing tests that make every change in an area slow or risky | Low coverage in code nobody changes |
| Toil: repeated manual work a machine could do | A one-off manual fix |

If you cannot name the interest, it is a preference, not debt. Preferences are fine to fix opportunistically (when you are already changing that code), but they do not go on the register.

## How debt gets there

```mermaid
quadrantChart
    title How the debt was taken on
    x-axis Reckless --> Prudent
    y-axis Inadvertent --> Deliberate
    quadrant-1 Deliberate and prudent
    quadrant-2 Deliberate and reckless
    quadrant-3 Inadvertent and reckless
    quadrant-4 Inadvertent and prudent
    Ship v1 without idempotency keys: [0.72, 0.85]
    No design for retries at all: [0.2, 0.25]
    Shared pool while batch was small: [0.74, 0.65]
    Flag store that later needed audits: [0.74, 0.3]
    Skip tests to hit a demo: [0.25, 0.75]
```

This two-axis view (deliberate or inadvertent, prudent or reckless) is Martin Fowler's [technical debt quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html), a common way to talk about origins. It matters for blame-free conversations and for prevention, but it does not change the priority: a prudent shortcut and a reckless one cost the same interest. Prioritise on interest, discussed in [guide 03](03-scoring-by-cost-of-delay.md).

## The kinds, and how each charges interest

| Kind | Examples at Northwind Ledger | Interest shows up as | Measure it with |
|---|---|---|---|
| **Code debt** | Duplicated validation logic in five handlers; a hand-rolled feature flag store | Slower changes; bugs fixed in one copy and not the others | Lead time for changes in the area; bugs that recur |
| **Architecture debt** | Shared connection pool for API and batch work; payout API v1 without idempotency keys | Incidents; changes that need several teams; scaling ceilings | Incidents by contributing factor; cross-team change count |
| **Test debt** | Flaky integration suite (22% of runs retried); no tests around rounding | Slow CI, fear of changing code, escaped bugs | CI retry rate, time to green, escaped defects |
| **Dependency debt** | PostgreSQL 14 nearing end of support; an SDK pinned to an old major version | Security exposure; a forced, rushed upgrade at the worst time | Versions behind; end-of-support dates |
| **Infrastructure debt** | Hand-built servers; config outside version control; config changes without a canary | Drift, slow recovery, change-caused incidents | Time to rebuild an environment; change failure rate |
| **Operational debt (toil)** | Bank return files reconciled by hand every morning | Engineer-hours every week; mistakes in manual steps | Hours per week, from a time diary or tickets labelled `toil` |
| **Documentation and knowledge debt** | Only two people know the batch pause flag | Slow incidents; work stops when someone is away | Incident response delays; questions in support channels |
| **Data debt** | Inconsistent currency fields; corrections applied in place historically | Wrong reports; slow, manual investigations | Data quality checks failing; reconciliation effort |

Notice how many of these appear in the [INC-3104 postmortem](../incidents/examples/postmortem-inc-3104.md): architecture debt (shared pool), infrastructure debt (config without canary), code debt in the SDK (retries without jitter), documentation debt (stale runbook, only two people knowing a flag). Postmortems are one of the best sources of register items.

## Interest profiles

Debt does not all grow the same way. The shape matters for scheduling.

| Profile | Description | Example | Scheduling rule |
|---|---|---|---|
| Steady | Same cost every week | Toil of 14 hours a week | Rank by cost of delay per week |
| Growing | Cost rises as usage grows | Hot-row contention as posting volume grows 40% a year | Fix before it crosses a threshold; plot the trend |
| Fixed date | Little cost until a date, then a large one | End of support, a certificate authority change, a regulation | Schedule backwards from the date with a margin |
| Lottery | Usually nothing; occasionally a large incident | No idempotency keys: rare duplicate payouts | Expected cost per week = likelihood x impact / 52 |

The lottery profile is where teams under-invest: a year with no incident feels like proof the debt is harmless.

## Recognising debt worth paying

Pay it down when at least one is true:

- It charges interest you can measure, and the cost of delay per week divided by the effort (CD3) beats other work.
- It has a fixed date in the next 12 months.
- It is a contributing factor in a SEV1 or SEV2 postmortem.
- It blocks a roadmap item, so the roadmap item's value depends on it.

Leave it when the code is stable and rarely changed, when the system is scheduled to be replaced within the payback period, or when the fix costs more than the interest you will pay over the remaining life of the system.

## Checklist

- [ ] Each candidate item names its interest, in hours, incidents or risk.
- [ ] Preferences without interest are left out of the register.
- [ ] The kind and the interest profile are recorded.
- [ ] Postmortem contributing factors are reviewed for register items.

Next: [the debt register](02-the-debt-register.md).
