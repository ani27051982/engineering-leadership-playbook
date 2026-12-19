---
# Blameless postmortem template: written within five working days of a SEV1 or SEV2.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: postmortem" in the
# header comment instead.
required_sections:
  - Summary
  - Impact
  - Timeline
  - Detection
  - Response
  - Contributing factors
  - What went well
  - Where we got lucky
  - Action items
  - Lessons
---

# Postmortem: {{ INC-NNNN }}, {{ symptom-first title }}

| Field | Value |
|---|---|
| Severity | {{ SEV level }} |
| Date | {{ YYYY-MM-DD }} |
| Authors | {{ names }} |
| Review meeting | {{ date }} |
| Status | Draft / Reviewed / Action items closed |

> Blameless: describe what people knew and why their actions made sense at the time. Name systems and decisions, not culprits.

## Summary

{{ Four sentences: what broke, for whom, for how long, and the main fix. }}

## Impact

| Measure | Value |
|---|---|
| Duration of customer impact | {{ minutes }} |
| Customers or requests affected | {{ count and share }} |
| Money or data affected | {{ amounts, records, whether corrected }} |
| SLO error budget used | {{ share of the 30-day budget }} |
| Support tickets | {{ count }} |

## Timeline

{{ The key events from the scribe's timeline, in UTC. Link the full timeline. }}

## Detection

{{ How we found out, how long it took, and whether an alert or a customer told us first. What would have detected it sooner? }}

## Response

{{ What helped and what slowed us down: access, runbooks, tooling, people we could not reach, wrong hypotheses and why they looked right. }}

## Contributing factors

{{ Several factors, not one root cause. For each: what it was, why it existed, and how it combined with the others. Ask "how did this make sense at the time?" instead of "who did this?". }}

## What went well

- {{ thing that worked, and why }}

## Where we got lucky

- {{ thing that would have made it much worse, and did not happen }}

## Action items

| ID | Action | Type | Priority | Owner | Due | Ticket |
|---|---|---|---|---|---|---|
| {{ AI-1 }} | {{ action with a done-condition }} | Prevent / Detect / Mitigate / Process | P1 / P2 / P3 | {{ name }} | {{ date }} | {{ link }} |

## Lessons

{{ What we learned that applies beyond this incident, and who else should hear it. }}
