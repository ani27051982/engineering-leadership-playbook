<!--
Worked example of a design doc: moving the Northwind Ledger posting engine to event sourcing.
Author: Animesh Kumar Dubey
template: design-doc
Fictional: the company, people, numbers and incidents are invented for teaching.
-->

# Design doc: an append-only journal for the posting engine

| Field | Value |
|---|---|
| Author(s) | Ledger Core team (tech lead: R. Okafor) |
| Reviewers | Security (M. Lindqvist), Data platform (S. Iyer), SRE on-call owner (T. Brandt), Finance systems (J. Mensah) |
| Status | Approved, with conditions from the review |
| Decision needed by | 14 March, so the work fits in Q2; after that the Q3 peak freeze moves cutover to October |
| Related | ADR-0007 (journal as the source of truth), ADR-0008 (projections rebuilt from the journal), INC-2291 postmortem |

## Summary

The posting engine stores each account's balance as a row that is updated in place, which makes the busiest accounts a lock hotspot and leaves us unable to say what a balance was at a past moment without replaying application logs. We propose an append-only journal in PostgreSQL as the source of truth, with balances computed as projections that can be rebuilt. The main trade-off is more storage and a new class of bugs (projection lag) in exchange for removing the hot-row ceiling and getting an exact history. Build cost is about 26 engineer-weeks and run cost rises by roughly 3,100 a month. Cutover finishes by the end of June, before the Q3 peak.

## Context

The posting engine turns API requests ("move 120.00 from the marketplace float to seller 8812") into double-entry postings. Today each posting runs one transaction that inserts two rows into `postings` and updates two rows in `balances`.

| Measure (last 90 days) | Value |
|---|---|
| Postings per second, daily peak | 1,450 |
| Postings per second, Black Friday peak last year | 2,900 |
| Share of postings that touch one of the 40 platform float accounts | 61% |
| p99 posting latency at daily peak | 340 ms (SLO: 250 ms) |
| Lock wait timeouts per day at peak | 1,200 to 4,000 |
| Time to answer "what was this balance at 23:59 on the 31st?" | 2 to 6 hours of an engineer replaying logs |

Three things hurt:

1. **Hot rows.** Every posting to a float account takes a row lock on the same `balances` row. Throughput on one float account tops out near 900 postings per second in load tests. We expect a peak of 4,000 this Black Friday, and one large marketplace's sale can put most of it on one float account.
2. **No history.** Finance closes the month by asking for balances "as of" a timestamp. The `postings` table has the movements, but corrections were applied as in-place updates until last year, so replaying them does not reproduce the stored balance for 0.3% of accounts.
3. **INC-2291.** A retry after a lock timeout posted a payout twice for 212 sellers. The idempotency key was checked before the transaction, not inside it. We fixed that bug, but the design makes the class of bug easy to write.

## Goals and non-goals

**Goals:**

- p99 posting latency below 120 ms at 4,000 postings per second on a single float account (load test, production-sized data).
- Balance at any past timestamp answered in under 2 seconds for any account, for the last 7 years.
- Every balance change traceable to exactly one journal entry with an idempotency key, enforced by a unique constraint.
- Projections rebuildable from the journal in under 4 hours for the full history.

**Non-goals:**

- Moving off PostgreSQL. The team runs it well and the data volume (about 15 TB in 7 years) does not need anything else.
- Multi-region writes. The ledger stays single-writer in one region; the read replicas in the second region are unchanged.
- Changing the public API. Clients keep calling the same endpoints with the same payloads.
- Real-time analytics on the journal. The data platform team will consume the change stream separately.

## Options considered

| Criterion | A: journal in PostgreSQL with projections | B: journal in a log broker, projections in PostgreSQL | C: keep mutable balances, add an audit table and sharded float accounts | D: do nothing |
|---|---|---|---|---|
| Meets the latency goal at 4,000/s | Yes (no hot row on the write path) | Yes | Partly: sharding float accounts into 16 sub-accounts reaches about 3,000/s | No |
| Exact history | Yes, by construction | Yes, if retention is infinite and compaction is off | Yes from now on, not for the past | No |
| Effort | 26 engineer-weeks | 40 engineer-weeks, plus a new system to run | 12 engineer-weeks | 0 |
| Run cost per month | +3,100 | +7,800 (broker cluster, storage, support) | +900 | 0, but peak risk |
| Operational risk | Medium: projection lag | High: new technology on the critical path | Low | High at peak |
| Reversibility | Medium: dual write keeps the old tables for 2 months | Low | High | n/a |

### Option A: journal in PostgreSQL with projections

```mermaid
flowchart LR
    API[posting API] -->|1. claim the key| K
    API -->|2. append two entries| J
    API -->|3. queue the event| O
    subgraph TX[one PostgreSQL transaction]
        K[(posting_keys<br/>idempotency key as<br/>primary key)]
        J[(journal_entries<br/>append-only,<br/>partitioned by month)]
        O[(outbox)]
    end
    O --> R[projection workers]
    R --> B[(account_balances<br/>projection)]
    R --> S[(daily snapshots<br/>projection)]
    Q[balance query] --> B
    H[as-of query] --> S
    H --> J
    subgraph KEY[Color key]
        direction TB
        k1[APIs and queries] ~~~ k2[Written in the posting transaction]
        k2 ~~~ k3[Workers] ~~~ k4[Projections, can be rebuilt]
    end
    classDef caller fill:#dbeafe,stroke:#1d4ed8,color:#111827
    classDef truth fill:#dcfce7,stroke:#15803d,color:#111827
    classDef worker fill:#fef3c7,stroke:#b45309,color:#111827
    classDef proj fill:#ede9fe,stroke:#6d28d9,color:#111827
    class API,Q,H,k1 caller
    class K,J,O,k2 truth
    class R,k3 worker
    class B,S,k4 proj
```

Each posting appends two rows to `journal_entries` in one transaction. The same transaction first inserts the idempotency key into `posting_keys`, a small table without partitions where the key is the primary key, so a retry fails there and becomes a no-op. The constraint cannot sit on `journal_entries` itself: one posting writes two rows with the same key, and PostgreSQL only accepts a unique constraint on a partitioned table if it includes the partition column, which would let the same key in again next month. The current balance is a projection kept by workers that read the outbox in order; for float accounts the projection is updated in batches of up to 500 entries every 50 ms, so the hot row disappears from the write path. Overdraft checks for ordinary accounts lock that account's row, then read the projection plus the unprojected tail (bounded by the lag alarm), so two withdrawals at the same moment cannot both pass; float accounts are allowed to go negative within a limit and are not checked per posting. An as-of query reads the last daily snapshot before the timestamp and adds the entries between the two.

The pattern, its failure modes and a runnable version are in [event sourcing and CQRS](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/event-sourcing-cqrs); the outbox is described in [transactional outbox](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/transactional-outbox).

Where it fails: if projection workers fall behind, balances shown to sellers lag. We bound this with an alarm at 5 seconds of lag and a page at 30 seconds.

### Option B: journal in a log broker

The journal lives in a partitioned topic with infinite retention; projections are built in PostgreSQL. It scales further than we need, but puts a system no one on the team has run in production on the money path, and exactly-once delivery from broker to projection needs idempotent consumers anyway, so we would still build most of option A.

### Option C: mutable balances, audit table and sharded float accounts

Split each float account into 16 sub-accounts and sum them on read; add a trigger-written audit table. It is the cheapest path to the peak, but history starts only from the day we ship, and the double-posting bug class remains.

## Decision

Option A. It meets every goal at about two thirds of the effort of option B and less than half its run cost, and keeps us on technology we already run. The deciding criteria were the exact history (Finance's month-end close) and removing the hot row from the write path. We give up read-your-own-write on float account balances: they can be up to 5 seconds stale in normal operation. Finance confirmed in writing that this is acceptable. The decision is recorded in ADR-0007; the projection rebuild rule is ADR-0008.

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Projection lag shows sellers a stale balance during peak | Medium | Support tickets, payouts delayed by minutes | Lag alarm at 5 s, page at 30 s; payouts read the journal tail, not the projection | R. Okafor |
| A projection bug produces a wrong balance | Medium | Wrong balance shown until rebuilt | Nightly job recomputes every balance from the journal and compares; any difference pages | S. Iyer |
| Journal growth outruns storage | Low | Write outage | Monthly partitions, 18-month hot retention, older partitions moved to cheaper storage; alert at 70% disk | T. Brandt |
| Dual-write period doubles write load | Medium | Higher latency in May | Load test at 2x peak before dual write starts; dual write can be switched off by flag | R. Okafor |
| Finance reports depend on the old `balances` table | High | Broken month-end reports | Compatibility view with the same name and columns for 6 months | J. Mensah |

## Rollout

1. **Shadow (2 weeks).** Write the journal alongside the old tables. Projections run but nothing reads them. Exit: nightly comparison shows zero differences for 7 days in a row.
2. **Read from projections for internal tools (1 week).** Exit: no differences reported, lag p99 below 1 s.
3. **Cut over by cohort.** 1% of accounts, then 10%, 50%, 100%, each held for 48 hours. Float accounts go last. Stop if p99 latency rises above 150 ms or any balance difference appears. Rollback is a flag flip that takes effect in under a minute; the old tables are still written, so nothing is lost.
4. **Stop dual writes** two months after 100%, once a month-end close has run on the new path.
5. **Drop the old `balances` table** after a further month, behind the compatibility view.

SRE on-call is briefed before each step, and Ledger Core has a second on-call during cohort steps.

## Cost

| Item | Estimate |
|---|---|
| Build | 26 engineer-weeks (3 engineers for about 9 weeks) |
| Storage | +2.1 TB in year one, about +1,400 a month |
| Compute for projection workers and the larger primary | +1,700 a month |
| Run cost at 3x today's load | about +9,300 a month if storage and compute both grow in line with postings |
| On-call | One more alert family; expect 1 to 2 pages a month in the first quarter |
| Cost of not doing it | At the expected peak, lock timeouts would fail an estimated 2% to 4% of postings for several hours; INC-2291 alone took 140 engineer-hours and 212 manual corrections |

## Open questions

- Do we keep 7 years of journal online or move entries older than 18 months to cold storage with a slower as-of query? Finance (J. Mensah) to decide by 7 March.
- Which team owns the nightly comparison job after launch? Proposed: Ledger Core. To be agreed at the architecture review on 10 March.
