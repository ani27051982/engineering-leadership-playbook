---
# Design doc template: copy this file to start a design doc.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: design-doc" in
# the header comment instead. tools/check_templates.py checks the headings.
required_sections:
  - Summary
  - Context
  - Goals and non-goals
  - Options considered
  - Decision
  - Risks
  - Rollout
  - Cost
  - Open questions
---

# Design doc: {{ short name of the change }}

| Field | Value |
|---|---|
| Author(s) | {{ name, team }} |
| Reviewers | {{ named people, one per concern: security, data, on-call owner }} |
| Status | Draft / In review / Approved / Superseded by {{ link }} |
| Decision needed by | {{ date, and what slips if it is late }} |
| Related | {{ RFC link, ADRs, tickets, previous docs }} |

> Delete every hint in double braces. A reviewer should be able to read the Summary and the Decision and know what you will build, what you will not, and what it costs.

## Summary

{{ Five sentences at most: the problem, the proposal, the main trade-off, the cost, and the date it ships. }}

## Context

{{ What exists today, with numbers: traffic, data size, error rates, incidents, cost. Link to dashboards. Say who is hurting and how often. A reader from another team should understand why this is worth doing now. }}

## Goals and non-goals

**Goals** (each one measurable):

- {{ Goal, with the metric and the target, e.g. "p99 posting latency below 120 ms at 3x today's peak" }}

**Non-goals** (things a reader might expect, that you will not do):

- {{ Non-goal, and why it is out of scope }}

## Options considered

{{ At least three options, one of which is "do nothing" or "the smallest change". Use the same criteria for every option. }}

| Criterion | Option A: {{ name }} | Option B: {{ name }} | Option C: do nothing |
|---|---|---|---|
| Meets goals | | | |
| Effort (engineer-weeks) | | | |
| Run cost per month | | | |
| Operational risk | | | |
| Reversibility | | | |

### Option A: {{ name }}

{{ How it works, a diagram if it helps, what it is good at, where it fails. }}

### Option B: {{ name }}

{{ Same structure. }}

## Decision

{{ The option you chose, the two or three criteria that decided it, and what you gave up. If this decision is hard to reverse, record it as an ADR and link it here. }}

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| {{ what could go wrong }} | Low / Medium / High | {{ who is hurt, how badly }} | {{ what you will do }} | {{ name }} |

## Rollout

{{ Phases with entry and exit criteria, feature flags, the metric that tells you to stop, how to roll back and how long a rollback takes, data migration steps, and who is on call during each phase. }}

## Cost

{{ Build cost in engineer-weeks, run cost per month (compute, storage, licences, vendor API calls), on-call and support load, and the cost of not doing it. }}

## Open questions

- {{ Question, who answers it, and by when }}
