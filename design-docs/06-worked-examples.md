<!--
Guide: a walk through the two worked design docs, and what each one teaches.
Author: Animesh Kumar Dubey
-->

# Worked examples: an event-sourced ledger and an LLM gateway

Author: Animesh Kumar Dubey

Two complete design docs from Northwind Ledger, the fictional company used throughout this playbook. Both fill every section of the [template](templates/design-doc.md), and `make check` proves it. This guide points out the choices that make them work, so you can copy the moves rather than the words.

| Example | What it teaches | Related records |
|---|---|---|
| [Append-only journal for the posting engine](examples/ledger-event-sourcing.md) | A data model change on the money path: proving correctness during migration, choosing what staleness is acceptable, and dual writes | [ADR-0007](examples/adr-0007-journal-source-of-truth.md), [Ledger Core ADR log](examples/adr-log-ledger-core.md) |
| [One gateway for every model call](examples/llm-gateway.md) | A new shared platform service: control versus convenience, privacy as a goal, and getting teams to adopt it | [Design review checklist](examples/llm-gateway-review.md) |

## Example 1: moving the ledger to event sourcing

### Why the Context works

It opens with a table of six measured numbers, three of which are the problems (p99 at 340 ms against a 250 ms SLO, lock timeouts, 2 to 6 hours for an as-of query). It names an incident by ID with its cost. A reviewer from another team can see within a minute why this is urgent and why now: the next peak is 4,000 postings per second, one large sale can put most of them on one account, and the current ceiling per account is 900.

### The goals are testable

Each goal states the load, the data set and the measurement: "p99 below 120 ms at 4,000 postings per second on a single float account (load test, production-sized data)". After launch the team ran exactly that test and reported the number in the launch review.

### The non-goals stop the obvious threads

"Moving off PostgreSQL" and "multi-region writes" are the two questions a reviewer would otherwise ask about a ledger redesign. Answering them up front saved, by the team's count, two review rounds.

### The Decision says what was given up

"We give up read-your-own-write on float account balances: they can be up to 5 seconds stale." That trade-off was then confirmed in writing by Finance and recorded in ADR-0007's Consequences. Any future feature that assumes exact float balances will hit that sentence in review.

### The rollout proves correctness before trusting it

Shadow writes with a nightly full comparison, then internal readers, then cohorts with a stop condition and a one-minute rollback, then a month-end close on the new path before the old tables go. The correctness check (recompute every balance from the journal, compare, page on any difference) stays after launch as a permanent safety net.

For the mechanics behind the design, see the engineering-tutorials lessons on [event sourcing and CQRS](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/event-sourcing-cqrs), [idempotency keys](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/idempotency-keys) and the [payment system](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/payment-system).

### What a reviewer pushed back on

The SRE reviewer's blocking comment was on the risk table: projection lag had a mitigation but no owner and no page threshold. The fix (alarm at 5 seconds, page at 30, payouts read the journal tail) is now in the doc. This is the most common blocking comment on event-sourced designs: the read side is eventually consistent, and someone must own "eventually".

## Example 2: adding an LLM gateway

### The Context table makes cost and risk visible per team

One row per team: use, call volume, monthly spend and whether prompts contain personal data. That table did more to get agreement than any argument: three of five teams were sending personal data, two of them without an agreement, and nobody had seen the numbers side by side.

### Privacy is a goal with a number

"False-negative rate below 1% on the labelled test set of 2,000 support messages" turns "we will redact personal data" into something CI can check. The test set is a deliverable of the project.

### Options are compared on control, not features

The deciding criterion was "central control of keys and egress", which only options A and B met. The client library option was cheaper and is what most teams asked for; the doc explains why it solves convenience and not control. Saying this plainly in Options is what let the Decision be short.

### The rollout orders teams by risk

Teams with no personal data move first, then teams with personal data and redaction enforcing, then the team whose quality is most sensitive to redaction. The egress firewall, closed in week 10 and in week 12 for the last team, is what makes 100% adoption a fact rather than a hope; without it, the goal "100% of calls through the gateway" would rely on goodwill.

### The review added three conditions

The [filled checklist](examples/llm-gateway-review.md) shows the security and privacy review. Three conditions came out: automated key rotation, tokens scoped per use case to limit the blast radius, and a retention decision before personal data flows. None blocked approval; all had owners and dates.

## Patterns worth copying

| Pattern | Where | Why it works |
|---|---|---|
| A measured table in Context | Both | Reviewers argue less with numbers than with adjectives |
| Non-goals that answer the obvious question | Ledger | Ends review threads before they start |
| "We give up..." in the Decision | Ledger | The cost is recorded where future readers look |
| A test set as a project deliverable | Gateway | Makes a fuzzy goal (privacy) checkable in CI |
| A control that enforces adoption | Gateway | The firewall turns the goal into a fact |
| A permanent correctness check | Ledger | The migration safety net becomes production monitoring |

## Exercise

Take a change your team is planning. Score it with the test in [guide 01](01-when-to-write-a-design-doc.md). If it scores 4 or more, write only the Summary, Context table and Goals, and send those three sections to two reviewers. Their questions will tell you which sections need the most work.
