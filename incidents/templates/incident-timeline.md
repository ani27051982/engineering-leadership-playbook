---
# Incident timeline template: the scribe's running log during an incident.
# Author: Animesh Kumar Dubey
# Delete this front matter in a saved copy and put "template: incident-timeline"
# in the header comment instead.
required_sections:
  - Incident
  - Roles
  - Timeline
  - Key timestamps
---

# Timeline: {{ INC-NNNN }}

## Incident

| Field | Value |
|---|---|
| Title | {{ symptom-first title, e.g. "Payout API returns 503 in eu-west" }} |
| Severity | {{ SEV1-SEV4, and every change with its time }} |
| Channel | {{ incident channel name }} |
| Bridge | {{ call link }} |

## Roles

| Role | Person | From (UTC) | Handed over to |
|---|---|---|---|
| Incident commander | {{ name }} | {{ HH:MM }} | |
| Comms lead | {{ name }} | {{ HH:MM }} | |
| Scribe | {{ name }} | {{ HH:MM }} | |
| Subject experts | {{ names and areas }} | {{ HH:MM }} | |

## Timeline

All times UTC. One line per event: what happened, who did it, and the evidence (graph, log query, command). Mark decisions with **Decision** and hypotheses with **Hypothesis**.

| Time | Event | Who | Evidence |
|---|---|---|---|
| {{ HH:MM }} | {{ event }} | {{ name or system }} | {{ link }} |

## Key timestamps

| Milestone | Time (UTC) |
|---|---|
| Impact started | {{ HH:MM }} |
| Detected (first alert or report) | {{ HH:MM }} |
| Acknowledged | {{ HH:MM }} |
| Incident declared | {{ HH:MM }} |
| Mitigated (impact stopped) | {{ HH:MM }} |
| Resolved (back to normal, no follow-up risk) | {{ HH:MM }} |
