<!--
Guide: deciding whether a change needs a design doc, an ADR, or neither.
Author: Animesh Kumar Dubey
-->

# When a design doc is worth writing

Author: Animesh Kumar Dubey

A design doc costs its author two to five days and each reviewer one to two hours. At Northwind Ledger (a fictional payments company used throughout this playbook) a typical doc has five reviewers, so a doc costs roughly 25 to 50 engineer-hours before a line of code is written. That is cheap for a change that would cost 20 engineer-weeks to undo, and wasteful for one you can revert in an afternoon. This guide gives you a test for telling the two apart.

## What a design doc is for

A design doc does three jobs. If a change needs none of them, skip the doc.

1. **Find the mistake while it is cheap.** A wrong data model found in review costs a comment; found after launch it costs a migration.
2. **Get agreement from the people who will pay for the change.** On-call, security, finance, the teams whose APIs move.
3. **Leave a record** of why the system looks the way it does, for the engineer who joins in two years.

It is not a progress report, a substitute for talking, or a way to get permission for something already built.

## The test

Score the change on five questions. Write a design doc at 4 points or more; write an ADR alone at 2 or 3; at 0 or 1, a good pull request description is enough.

| Question | Points |
|---|---|
| Would undoing it take more than 2 engineer-weeks? | 2 |
| Does it change a contract other teams depend on (API, event schema, data ownership)? | 2 |
| Does it touch money, personal data, authentication or an SLO-bearing path? | 1 |
| Is there more than one reasonable way to do it, and reasonable people would disagree? | 1 |
| Will it take more than 4 engineer-weeks to build? | 1 |
| Does it add a new technology, vendor or always-on service to run? | 1 |

Examples from Northwind Ledger:

| Change | Score | Outcome |
|---|---|---|
| Move balances to an append-only journal | 2 + 2 + 1 + 1 + 1 + 0 = 7 | Design doc ([worked example](examples/ledger-event-sourcing.md)) |
| Route every model call through a gateway | 0 + 2 + 1 + 1 + 1 + 1 = 6 | Design doc ([worked example](examples/llm-gateway.md)) |
| Store amounts as integer minor units | 2 + 0 + 1 + 0 + 0 + 0 = 3 | ADR only |
| Add a column for a merchant's tax region | 0 + 0 + 0 + 0 + 0 + 0 = 0 | Pull request |
| Upgrade PostgreSQL 15 to 17 | 0 + 0 + 1 + 0 + 1 + 0 = 2 | ADR plus a migration plan from [tech debt guide 05](../tech-debt/05-migrations-and-deprecations.md) |

```mermaid
flowchart TD
    A[Change proposed] --> B{Score 4 or more?}
    B -- yes --> C[Design doc<br/>then ADRs for its key decisions]
    B -- no --> D{Score 2 or 3?}
    D -- yes --> E[ADR only]
    D -- no --> F[Pull request description]
    C --> G{Contested across teams<br/>or org-wide?}
    G -- yes --> H[RFC process, guide 04]
    G -- no --> I[Team review]
```

## Write the one-pager first

Before the full template, write a one-page summary: the problem with one number, the proposal in three sentences, the two alternatives you rejected, and the cost. Send it to two people: the most senior engineer who will review the doc and the on-call owner of the system. Ask one question: "Is this worth a full doc, and what would you need to see in it?"

About a third of one-pagers at Northwind Ledger end there, either because the reviewers point to an existing solution or because the change turns out to be small. That saves days.

## Signs you are writing the doc too late

- The code is already merged behind a flag, and the doc describes it.
- The "Options considered" section has one real option and two straw men.
- Reviewers' comments start with "Why not just..." and you have no answer in the doc.
- The launch date is fixed and earlier than the review could finish.

A doc written after the fact is still useful as a record; call it what it is ("design record") and skip the review ceremony.

## Signs you are writing the doc too early

- You cannot fill in the Context section with numbers because nobody has measured anything.
- The goals are "explore" or "evaluate". Run a spike of one to two weeks with a written question and a time box, then write the doc with the answer.
- The doc would be thrown away if a pending decision (budget, reorganisation, vendor contract) goes the other way.

## How long it should be

| Change size | Target length | Reviewers |
|---|---|---|
| ADR | 1 page | 2 to 3 |
| Team-level design doc | 3 to 6 pages | 3 to 5, one per concern |
| Cross-team or org-wide RFC | 6 to 12 pages, with appendices | 5 to 8, plus an open comment period |

Past 12 pages, split the doc. Reviewers stop reading carefully after about 20 minutes, and the comments thin out in the second half.

## Checklist before you start

- [ ] The change scores 4 or more on the test, or a reviewer asked for a doc.
- [ ] The one-pager has been read by a senior reviewer and the on-call owner.
- [ ] You have the numbers for the Context section, or a plan to get them this week.
- [ ] You know who decides, and by when.
- [ ] You have blocked the time to write it: two to five days, not between meetings.

Next: [the design doc template, section by section](02-the-design-doc-template.md).
