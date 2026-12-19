<!--
Guide: running migrations and deprecations that finish, from inventory to deletion.
Author: Animesh Kumar Dubey
-->

# Migration and deprecation playbooks

Author: Animesh Kumar Dubey

Most expensive debt is paid down through a migration: from an old API, library, data store or platform to a new one. Migrations fail in a predictable way: the first 80% of consumers move quickly, the last 20% take longer than everything before, and the old system lives on for years at full running cost. This guide is about finishing. Templates: [migration plan](templates/migration-plan.md) and [deprecation notice](templates/deprecation-notice.md). Worked examples: [payout API v1 to v2 migration plan](examples/migration-plan-payout-api-v2.md) and [its deprecation notice](examples/deprecation-notice-payout-api-v1.md).

## Before you start

Answer four questions in writing:

1. **Is the new thing ready?** Generally available, documented, with an owner on call and a track record in production. Migrating people onto something unfinished creates two migrations.
2. **Who does the work?** The platform team, each consumer, or a dedicated migration squad. "Each consumer, on their own time" works only for trivial changes.
3. **What does running both cost per week?** This is the cost of delay of the migration, and the number that keeps it funded (see [guide 03](03-scoring-by-cost-of-delay.md)).
4. **What is the end date, and what happens on it?** A migration without a removal date does not end.

## Inventory first

You cannot finish a migration whose consumers you cannot name. Build the inventory from evidence, not from a survey:

| Source | Finds |
|---|---|
| Gateway or access logs, tagged by caller identity | Every API consumer, with call volumes |
| Dependency graphs and lock files across repositories | Every library user, with versions |
| Database connection logs | Direct readers and writers of a data store, including the ones nobody remembers |
| Cron and job scheduler configs | Batch jobs |
| Egress logs | Consumers outside your network |

Tag each consumer with owner, usage, complexity and migration path (self-serve, assisted, done by us). The usual distribution: most consumers are simple and self-serve; a few are complex and need help; one or two have no owner at all and will be done by you.

## Pick a strategy

| Strategy | How | Use when |
|---|---|---|
| Strangler (incremental) | Route traffic piece by piece from old to new behind a facade | Large systems with many paths; rollback per piece needed |
| Dual write, backfill, switch reads | Write to both, backfill history, compare, then read from new | Data store migrations |
| Adapter | Keep the old interface, implemented on the new system | Many consumers who cannot change soon; the old contract is acceptable |
| Consumer migration with deprecation stages | Consumers change their code; you drive it with dates | API or library changes where the old contract is the problem |
| Big bang | Switch everything at once | Small, well-tested, easily reversible changes only |

The [strangler fig](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/strangler-fig) lesson in engineering-tutorials shows the first two strategies as runnable code, including shadow traffic, per-cohort routing, change data capture and rollback on SLO burn rate.

## Make the common case trivial

The best investment in a migration is tooling that turns the typical consumer's change into one line: a new SDK version that does the hard part, an automated code change (codemod) opened as a pull request in every repository, or a compatibility shim. In the payout example, SDK v5 generates and stores idempotency keys, so 31 of 38 marketplaces upgrade a dependency and pass one field.

## The deprecation stages

```mermaid
flowchart LR
    A[Announce<br/>new usage blocked] --> B[Warn<br/>headers, logs,<br/>build warnings]
    B --> C[Brownouts<br/>short scheduled failures]
    C --> D[Disable<br/>410 or hard error,<br/>quick re-enable]
    D --> E[Remove<br/>code, alerts, docs deleted]
```

| Stage | Purpose | Typical length |
|---|---|---|
| Announce | Everyone knows, new usage stops (blocked in code review or credentials) | Day 0 |
| Warn | Consumers who missed the announcement find out from their own logs | 1 to 3 months |
| Brownouts | Surface the consumers nobody knew about; their alerts fire for 15 minutes on a scheduled date, announced in advance | 2 to 6 weeks, 2 or 3 windows |
| Disable | Off, with a quick re-enable for emergencies | 2 to 4 weeks |
| Remove | Delete the code, tests, alerts, dashboards and docs | After 14 days of zero use |

Brownouts are the most effective and least used stage. A planned 15-minute failure, announced two weeks ahead, finds the unknown consumers at a time of your choosing instead of on removal day.

## Communicating

A deprecation notice answers six questions: what exactly is deprecated, why (in the consumer's terms), what to use instead (with a before-and-after snippet), the timeline, a checklist of what to do, and where to get help, including how to ask for an extension and who decides. The [template](templates/deprecation-notice.md) has a section for each.

Send it through every channel consumers read: email to owners, the changelog, response headers, build warnings, and account managers for external customers. Repeat at each stage.

## The long tail

The last 10% of consumers decides whether the migration finishes.

| Tactic | When |
|---|---|
| Do it for them | Unowned services, low-traffic jobs, consumers with no engineers |
| Escalate with numbers | A team with no progress for 3 weeks: their manager gets the cost-of-delay figure and the date |
| Grant time-boxed extensions | A consumer with a real constraint; one extension, with a date, decided by a named person |
| Adapter for the stragglers | When the remaining consumers can live with the old contract and an adapter is cheap |
| Remove on the date | After brownouts and warnings, the date holds; exceptions are explicit and rare |

## Tracking and finishing

- A dashboard of remaining usage by consumer, updated daily, reviewed weekly.
- A burn-down of consumers and of traffic share, shown in the engineering review monthly.
- A definition of done that includes deletion: zero usage for 14 days, then code, alerts, dashboards, docs and the cost line removed. Retire the register item with the measured outcome.

## Common failures

| Failure | Fix |
|---|---|
| New system not ready, consumers bounce back | Make readiness the entry criterion |
| Inventory from a survey | Build it from logs and dependency data |
| No end date | Set the removal date at announcement |
| Every consumer does it from scratch | Ship tooling for the common case first |
| Old system kept "just in case" | Delete it; the re-enable path covers the 410 period |
| Migration squad disbanded at 90% | Fund through removal; the last 10% is part of the work |

## Checklist

- [ ] Readiness, owner of the work, weekly cost of running both, and end date written down.
- [ ] Inventory built from logs and dependency data, every consumer named.
- [ ] Tooling makes the common case a one-line change.
- [ ] Deprecation notice sent through every channel, with stages and dates.
- [ ] Brownouts scheduled before removal.
- [ ] Remaining usage tracked daily; long tail has an owner.
- [ ] Done means deleted, and the register item is retired with its outcome.
