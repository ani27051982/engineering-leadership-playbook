<!--
Worked example of an ADR log for one team's repository.
Author: Animesh Kumar Dubey
template: adr-log
Fictional: the company, team and decisions are invented for teaching.
-->

# Architecture decision log: Ledger Core

## How we use ADRs

Ledger Core writes an ADR for any decision that is expensive to reverse (more than two engineer-weeks to undo), that other teams must follow, or that a future engineer would otherwise "fix" by accident. ADRs live in `docs/adr/` of the posting engine repository, numbered in order. The tech lead or any two senior engineers on the team can accept one after a 3-working-day comment period. An accepted ADR is never edited except to add "Superseded by ADR-NNNN" to its status.

## Log

| ADR | Decision | Status | Date | Superseded by |
|---|---|---|---|---|
| ADR-0001 | Amounts are stored as integer minor units with an ISO currency code | Accepted | 2021-02-03 | |
| ADR-0002 | Balances are updated in the posting transaction | Superseded | 2021-02-10 | ADR-0007 |
| ADR-0003 | Every write API takes an idempotency key | Accepted | 2021-06-22 | |
| ADR-0004 | Read replicas serve statements, never balance checks | Accepted | 2022-01-14 | |
| ADR-0005 | Currency conversion happens in the FX service, never in the ledger | Accepted | 2022-09-05 | |
| ADR-0006 | Corrections are reversing entries, not updates | Accepted | 2023-04-18 | |
| [ADR-0007](adr-0007-journal-source-of-truth.md) | The journal is the source of truth for balances | Accepted | 2025-03-12 | |
| ADR-0008 | Projections must be rebuildable from the journal in under 4 hours | Accepted | 2025-03-12 | |

## Review cadence

The log is reviewed at the first architecture review of each quarter: the tech lead reads every Accepted ADR's consequences and asks whether any assumption has changed. An ADR is reviewed early when an incident contradicts it, when its cost assumption is off by more than 50%, or when a dependency it relies on reaches end of life. The last review (January) found that ADR-0004's replica lag assumption needs re-measuring after the move to larger instances.
