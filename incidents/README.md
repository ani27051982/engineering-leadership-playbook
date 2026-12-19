<!--
Section index: incident response, on-call, postmortems and incident metrics.
Author: Animesh Kumar Dubey
-->

# Incidents

Author: Animesh Kumar Dubey

How to run an incident from the first page to the last closed action item: severity levels and roles, a sustainable on-call rotation and runbooks that work at 03:00, status updates and timelines, blameless postmortems, action items that actually close, and the metrics worth watching. One fictional incident, INC-3104 at Northwind Ledger, runs through every example.

## Guides

| # | Guide | What it gives you |
|---|---|---|
| 01 | [Severity levels and incident roles](01-severity-levels-and-roles.md) | A four-level ladder in business terms, a decision flow, the IC's first ten minutes, and handover |
| 02 | [On-call and runbooks](02-on-call-and-runbooks.md) | Rotation sizing, alert hygiene targets, the runbook structure, and a monthly on-call health review |
| 03 | [Status updates and timelines](03-status-updates-and-timelines.md) | Cadence by severity, weak versus strong updates, the scribe's marks, and the six key timestamps |
| 04 | [Blameless postmortems](04-blameless-postmortems.md) | Contributing factors over root cause, the review meeting, and a walk through INC-3104 |
| 05 | [Tracking action items to done](05-action-items-to-done.md) | Items that can close, priorities with deadlines, the tracking loop and the monthly report |
| 06 | [Incident metrics and their limits](06-incident-metrics-and-their-limits.md) | Precise MTTA/MTTR definitions, why medians, DORA read in pairs, and how each metric misleads |

## Templates

| Template | Use it for |
|---|---|
| [status-update](templates/status-update.md) | Each update the comms lead posts |
| [incident-timeline](templates/incident-timeline.md) | The scribe's running log |
| [postmortem](templates/postmortem.md) | The written review of a SEV1 or SEV2 |
| [runbook](templates/runbook.md) | One runbook per paging alert |

## Worked examples

| Example | Template |
|---|---|
| [INC-3104 status update 2](examples/status-update-inc-3104.md) | status-update |
| [INC-3104 timeline](examples/timeline-inc-3104.md) | incident-timeline |
| [INC-3104 postmortem](examples/postmortem-inc-3104.md) | postmortem |
| [Runbook: payout pool saturation](examples/runbook-payout-pool-saturation.md) | runbook |

## The lifecycle

```mermaid
sequenceDiagram
    participant M as Monitoring
    participant O as On-call
    participant IC as Incident commander
    participant C as Comms lead
    participant S as Scribe
    M->>O: Page (runbook linked)
    O->>IC: Declare, set severity
    IC->>C: Assign comms
    IC->>S: Assign scribe
    loop until mitigated
        IC->>O: Actions and decisions
        S->>S: Log events, hypotheses
        C->>C: Status update on cadence
    end
    IC->>C: Resolved
    S->>IC: Timeline exported
    IC->>IC: Postmortem in 5 days, action items tracked
```
