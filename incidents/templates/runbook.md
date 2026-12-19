---
# Runbook template: one runbook per alert, linked from the alert itself.
# Author: Animesh Kumar Dubey
# Delete this front matter in your copy and put "template: runbook" in the
# header comment instead.
required_sections:
  - Alert
  - Impact
  - Diagnose
  - Mitigate
  - Escalate
  - Verify
---

# Runbook: {{ alert name }}

Owner: {{ team }} · Last tested: {{ YYYY-MM-DD }} · Dashboard: {{ link }}

## Alert

{{ The alert's exact name, the query, the threshold, the window, and why that threshold. }}

## Impact

{{ What a customer sees when this fires, and the severity to declare if it does not clear in 15 minutes. }}

## Diagnose

1. {{ First check, with the exact query or command and what a bad result looks like }}

## Mitigate

1. {{ Safe first step that stops the impact, with the command; say how long it takes and how to undo it }}

## Escalate

| When | Who | How |
|---|---|---|
| {{ condition, e.g. not mitigated in 30 minutes }} | {{ team or role }} | {{ pager service, channel }} |

## Verify

{{ How to confirm the impact has stopped: the graph or query, the value it should return, and how long to watch before standing down. }}
