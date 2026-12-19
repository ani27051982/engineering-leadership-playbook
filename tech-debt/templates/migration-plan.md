---
# Migration plan template: moving consumers from an old system to a new one.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: migration-plan" in
# the header comment instead.
required_sections:
  - Summary
  - Inventory
  - Strategy
  - Phases
  - Rollback
  - Tracking
  - Done when
---

# Migration plan: {{ from old to new }}

## Summary

{{ What moves, why now, the end date, and what it costs to run both systems in the meantime. }}

## Inventory

| Consumer | Owner | Usage (calls/day, rows, jobs) | Complexity | Migration path |
|---|---|---|---|---|
| {{ service or team }} | {{ team }} | {{ number }} | Low / Medium / High | Self-serve / Assisted / Done by us |

## Strategy

{{ Strangler, dual write, backfill and switch, or big bang, and why. Who does the work: the platform team, each consumer, or a migration squad. What tooling makes the common case a one-line change. }}

## Phases

| Phase | Entry criteria | Work | Exit criteria | Dates |
|---|---|---|---|---|
| {{ phase }} | {{ entry }} | {{ work }} | {{ exit, measurable }} | {{ dates }} |

## Rollback

{{ For each phase: how to go back, how long it takes, what data could be lost or duplicated, and who can decide to roll back. }}

## Tracking

{{ The dashboard or query that counts remaining usage of the old system, updated daily, and where progress is reported. }}

## Done when

{{ The measurable end state: zero calls for 14 days, the old system deleted, the alerts and dashboards removed, the cost line gone from the bill. }}
