<!--
Guide: writing architecture decision records and keeping an ADR log that stays useful.
Author: Animesh Kumar Dubey
-->

# ADRs and the ADR log

Author: Animesh Kumar Dubey

A design doc explains a change; an architecture decision record (ADR) records one decision so that it survives the people who made it. Design docs go stale the week the system ships. ADRs stay true because they are never edited: when a decision changes, a new ADR supersedes the old one, and the log shows the chain.

Templates: [ADR](templates/adr.md) and [ADR log](templates/adr-log.md). Worked examples: [ADR-0007](examples/adr-0007-journal-source-of-truth.md) and the [Ledger Core ADR log](examples/adr-log-ledger-core.md).

## What deserves an ADR

Write an ADR when a decision meets at least one of these:

- It would take more than two engineer-weeks to reverse.
- Other teams or future code must follow it ("all model calls go through the gateway").
- A future engineer would plausibly "fix" it by accident ("why are amounts integers? let's use decimals").
- It was contested, and the losing argument will come back.

Do not write ADRs for choices that a linter, a code review or a library default already enforces. A log of 200 ADRs about formatting buries the 15 that matter.

## Anatomy

| Section | Length | What makes it good |
|---|---|---|
| Status | One line | Proposed, Accepted, Rejected, Deprecated or Superseded by ADR-NNNN |
| Context | 2 to 3 paragraphs | The forces and the numbers, written for someone with no background |
| Decision | 1 paragraph, "We will..." | Specific enough that a code reviewer can tell whether a change follows it |
| Consequences | 3 to 6 bullets | Both the good and the bad, and what to monitor |
| Alternatives rejected | 1 line each | The one reason each lost |

The Consequences section is where ADRs earn their keep. "Balance reads can be stale by up to 5 seconds" in ADR-0007 is the sentence that stops a future team building a feature that assumes they are exact.

## Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed: pull request opened
    Proposed --> Accepted: comment period ends, deciders approve
    Proposed --> Rejected: deciders decline
    Accepted --> Deprecated: no longer applies, nothing replaces it
    Accepted --> Superseded: a new ADR replaces it
    Superseded --> [*]
    Deprecated --> [*]
    Rejected --> [*]
```

Rules that keep the log trustworthy:

1. **One decision per ADR.** If the Decision paragraph has "and also", split it.
2. **Never edit an accepted decision.** Typos and broken links are fine; changing "We will" is not. Write a new ADR.
3. **Number in order, never reuse numbers.** Rejected ADRs keep their number; the record of what was rejected is valuable.
4. **Keep ADRs in the repository they govern**, in `docs/adr/`, reviewed by pull request. Wiki ADRs drift out of sight of the people changing the code.
5. **Link both ways.** The superseding ADR names the one it replaces, and the old one's status names the new one.

## The ADR log

The log is a table in `docs/adr/README.md`: number, one-line decision, status, date, superseded by. It answers "what have we decided?" in one screen, and it is the first thing to read when joining a team.

Review it once a quarter: read each accepted ADR's Consequences and ask whether an assumption has changed. Triggers for an early review:

- An incident whose postmortem contradicts an ADR.
- A cost assumption off by more than 50%.
- A dependency the ADR relies on reaching end of life.
- A new requirement (a regulation, a new region) that the Context did not consider.

At Northwind Ledger the quarterly review takes about 30 minutes for a log of 20 ADRs and typically produces one or two superseding ADRs a year per team.

## Who decides

| Scope | Decider | Comment period |
|---|---|---|
| Inside one service | Tech lead, or any two senior engineers on the team | 3 working days |
| Contract between teams | Tech leads of the affected teams | 5 working days |
| Organisation-wide (language, cloud, data store) | Architecture review, through the RFC process | 10 working days, see [guide 04](04-the-rfc-process.md) |

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| ADR written months after the decision | Context reconstructed from memory, often wrong | Write it in the same pull request as the first code that depends on it |
| Context with no numbers | Nobody can tell later whether the forces still hold | Put the measured figures and their date in Context |
| Consequences list only benefits | The cost surprises the next team | At least one "harder" bullet, with who pays |
| ADR used as a design doc | Ten pages, nobody reads it | Link the design doc; keep the ADR to one page |
| Log never reviewed | Superseded decisions still look current | Put the review on the quarterly architecture calendar |

## Checklist

- [ ] The decision is hard to reverse, cross-team, or contested.
- [ ] One decision, stated as "We will...".
- [ ] Context has numbers and a date.
- [ ] Consequences include at least one cost and one thing to monitor.
- [ ] The ADR log row is added in the same pull request.
- [ ] Any superseded ADR has its status updated.

Next: [the RFC process and review etiquette](04-the-rfc-process.md).
