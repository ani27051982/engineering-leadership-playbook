---
# Tech debt register template: one register per team, reviewed monthly.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: debt-register" in
# the header comment instead.
required_sections:
  - Owner and scope
  - Scoring
  - Register
  - Retired items
  - Review log
---

# Tech debt register: {{ team }}

## Owner and scope

{{ Team, the systems this register covers, the register owner (usually the tech lead), and where the tickets live. }}

## Scoring

Cost of delay per week = (engineer-hours lost per week x loaded hourly cost) + (incident cost per week) + (risk cost per week). CD3 = cost of delay per week / duration in weeks. Work the highest CD3 first. See guide 03 for the scales.

| Input | How we estimate it |
|---|---|
| Engineer-hours lost per week | {{ e.g. from the "toil" label on tickets, or a two-week time diary }} |
| Loaded hourly cost | {{ the figure finance gives, e.g. 95 per hour }} |
| Incident cost per week | {{ incidents per year x agreed cost per incident at that severity / 52 }} |
| Risk cost per week | {{ likelihood per year x impact / 52 }} |

## Register

| ID | Debt | Kind | Interest (symptom) | Cost of delay / week | Duration (weeks) | CD3 | Status | Owner |
|---|---|---|---|---|---|---|---|---|
| {{ TD-NN }} | {{ what it is }} | {{ kind }} | {{ what it costs us }} | {{ amount }} | {{ weeks }} | {{ CD3 }} | Open / Scheduled / In progress / Done | {{ name }} |

## Retired items

| ID | Debt | Retired on | Outcome measured |
|---|---|---|---|
| {{ TD-NN }} | {{ what it was }} | {{ YYYY-MM-DD }} | {{ e.g. toil down from 12 to 2 hours a week }} |

## Review log

| Date | Attendees | Changes |
|---|---|---|
| {{ YYYY-MM-DD }} | {{ names }} | {{ items added, rescored, scheduled }} |
