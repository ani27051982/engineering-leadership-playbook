---
# ADR log template: the index of every architecture decision in a repository.
# Author: Animesh Kumar Dubey
# Copy to docs/adr/README.md, delete this front matter and put
# "template: adr-log" in the header comment instead.
required_sections:
  - How we use ADRs
  - Log
  - Review cadence
---

# Architecture decision log: {{ system or team }}

## How we use ADRs

{{ One paragraph: what needs an ADR here (see the guide's test), where the files live, who can accept one, and how a superseded ADR is marked. }}

## Log

| ADR | Decision | Status | Date | Superseded by |
|---|---|---|---|---|
| ADR-{{ NNNN }} (link the file) | {{ one line }} | Accepted | {{ YYYY-MM-DD }} | |

## Review cadence

{{ When the log is reviewed (e.g. every quarter in the architecture review), who reviews it, and what triggers an early review: an incident that contradicts an ADR, a cost change over a threshold, a dependency end-of-life. }}
