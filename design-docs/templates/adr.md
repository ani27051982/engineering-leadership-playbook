---
# Architecture decision record (ADR) template: one decision per file.
# Author: Animesh Kumar Dubey
# Copy to docs/adr/NNNN-short-title.md in your repository, delete this front
# matter and put "template: adr" in the header comment instead.
required_sections:
  - Status
  - Context
  - Decision
  - Consequences
  - Alternatives rejected
---

# ADR-{{ NNNN }}: {{ decision in a short active sentence }}

Date: {{ YYYY-MM-DD }} · Deciders: {{ names }} · Design doc: {{ link or "none" }}

## Status

{{ Proposed / Accepted / Rejected / Deprecated / Superseded by ADR-NNNN. Never edit an accepted ADR's decision: write a new ADR that supersedes it. }}

## Context

{{ The forces at play: the requirement, the constraint, the numbers. Two or three paragraphs. Write it so that someone joining in two years understands why this was not obvious. }}

## Decision

{{ "We will ..." in one paragraph. Be specific enough that a code review can tell whether a change follows it. }}

## Consequences

- {{ What becomes easier }}
- {{ What becomes harder, and who pays for it }}
- {{ What we now have to monitor or revisit, with a date or a trigger }}

## Alternatives rejected

- {{ Alternative }}: {{ the one reason it lost }}
