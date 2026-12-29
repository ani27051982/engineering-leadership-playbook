<!--
Worked example of an architecture decision record, from the ledger event sourcing design doc.
Author: Animesh Kumar Dubey
template: adr
Fictional: the company, people and numbers are invented for teaching.
-->

# ADR-0007: The journal is the source of truth for balances

Date: 12 March · Deciders: R. Okafor, S. Iyer, T. Brandt, J. Mensah · Design doc: [append-only journal](ledger-event-sourcing.md)

## Status

Accepted. Supersedes ADR-0002 ("balances are updated in the posting transaction").

## Context

Balances are stored as mutable rows updated in the posting transaction. The busiest float accounts are a lock hotspot that caps throughput near 900 postings per second per account, against an expected peak of 4,000. Past balances cannot be reproduced exactly because corrections were applied in place until last year, and Finance needs exact as-of balances to close the month. INC-2291 showed that the idempotency check outside the transaction lets retries post twice.

## Decision

We will store every balance change as an immutable entry in `journal_entries`, appended in the posting transaction with a unique idempotency key. Balances, snapshots and every other view of money are projections derived from the journal. No code path may update or delete a journal entry; a correction is a new, reversing entry that references the original.

## Consequences

- Posting to a float account no longer locks a balance row, which removes the hot-row ceiling.
- Any balance at any past moment can be computed exactly.
- A retried posting is rejected by the unique constraint inside the transaction.
- Balance reads can be stale by the projection lag (alarm at 5 seconds). Callers that need an exact figure, such as payouts, must read the journal tail.
- Storage grows by about 2.1 TB a year; partitions older than 18 months move to cheaper storage. Revisit if growth exceeds 3 TB a year.
- Every new feature that needs a figure about money must define it as a projection, which takes longer to build than adding a column.

## Alternatives rejected

- Journal in a log broker: meets the goals but adds an unfamiliar system on the money path for about 14 more engineer-weeks.
- Sharded float accounts with an audit table: cheaper, but history starts only from launch and the double-posting bug class remains.
