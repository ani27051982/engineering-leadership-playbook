<!--
Section index: design docs, ADRs and the RFC process.
Author: Animesh Kumar Dubey
-->

# Design docs, ADRs and RFCs

Author: Animesh Kumar Dubey

How to decide whether a change needs a written design, how to write one that reviewers can act on, how to record decisions so they outlive the people who made them, and how to run a review that finds the security, privacy, cost and operability problems before launch. All examples are set at Northwind Ledger, a fictional company.

## Guides

| # | Guide | What it gives you |
|---|---|---|
| 01 | [When a design doc is worth writing](01-when-to-write-a-design-doc.md) | A six-question scoring test, the one-pager step, and signs you are too early or too late |
| 02 | [The design doc template, section by section](02-the-design-doc-template.md) | What goes in each of the nine sections, weak versus strong goals, and a pre-review checklist |
| 03 | [ADRs and the ADR log](03-adrs-and-the-adr-log.md) | What deserves an ADR, the lifecycle, who decides, and the quarterly log review |
| 04 | [The RFC process and review etiquette](04-the-rfc-process.md) | A 15-working-day process, roles, comment labels, and the decision meeting |
| 05 | [The design review checklist](05-design-review-checklist.md) | The questions behind each security, privacy, cost and operability check |
| 06 | [Worked examples](06-worked-examples.md) | A walk through two complete design docs and the patterns worth copying |

## Templates

| Template | Use it for |
|---|---|
| [design-doc](templates/design-doc.md) | A design doc or RFC |
| [adr](templates/adr.md) | One architecture decision |
| [adr-log](templates/adr-log.md) | The index of a repository's ADRs |
| [design-review-checklist](templates/design-review-checklist.md) | One reviewer's security, privacy, cost and operability review |

## Worked examples

| Example | Template |
|---|---|
| [Append-only journal for the posting engine](examples/ledger-event-sourcing.md) | design-doc |
| [One gateway for every model call](examples/llm-gateway.md) | design-doc |
| [Review of the LLM gateway design](examples/llm-gateway-review.md) | design-review-checklist |
| [ADR-0007: the journal is the source of truth](examples/adr-0007-journal-source-of-truth.md) | adr |
| [Ledger Core ADR log](examples/adr-log-ledger-core.md) | adr-log |

## How the pieces fit

```mermaid
flowchart LR
    T[Test in guide 01] -->|score 4+| D[Design doc]
    T -->|score 2-3| A[ADR]
    D -->|org-wide| R[RFC process]
    D --> C[Review checklist]
    R --> A
    C --> A
    A --> L[ADR log]
```
