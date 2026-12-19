<!--
Guide: making postmortem action items specific, prioritised and actually finished.
Author: Animesh Kumar Dubey
-->

# Tracking action items to done

Author: Animesh Kumar Dubey

A postmortem with open action items is a promise the organisation has not kept. Across many companies the pattern is the same: P1 items close, P2 items drift, P3 items are never done, and the same incident comes back eighteen months later with a new number. This guide is about writing action items that can be finished and building the loop that makes sure they are.

## Write items that can be closed

Every action item needs five things:

| Field | Rule | Bad | Good |
|---|---|---|---|
| Action | A verb and a done-condition | "Improve monitoring" | "Alert on pool wait time above 500 ms for 3 minutes, linked to a runbook" |
| Type | Prevent, Detect, Mitigate or Process | (none) | Detect |
| Priority | P1, P2 or P3, by the rules below | "High" | P1 |
| Owner | One named person, not a team | "SRE" | S. Ruiz |
| Due date and ticket | A date and a link in the team's normal tracker | "Q4" | 31 October, OBS-981 |

Avoid these, which never close:

- "Investigate..." with no decision at the end. Write "Decide whether X; if yes, open ticket for Y" instead.
- "Be more careful when..." People are already careful; change the system.
- "Rewrite the service." Too big for an action item; put it in the [debt register](../tech-debt/02-the-debt-register.md) with a cost of delay.
- Anything owned by "everyone".

## Priorities with teeth

| Priority | Meaning | Deadline | Who can defer it |
|---|---|---|---|
| P1 | Without it, the same incident can recur in the same way | 2 to 4 weeks; takes precedence over roadmap work | Director only, in writing |
| P2 | Reduces likelihood, speeds detection, or shortens the next incident substantially | 1 quarter | Engineering manager, with a new date |
| P3 | Nice to have | Best effort; reviewed after 1 quarter and closed or moved to the debt register | Tech lead |

Have the types balanced. A postmortem with only "Process" items (training, documentation, reminders) usually means the system was not changed. INC-3104 has four Prevent or Mitigate items, one Detect, one Process.

## The tracking loop

```mermaid
flowchart LR
    P[Postmortem review] --> T[Tickets in team trackers<br/>label: postmortem]
    T --> W[Weekly: team reviews<br/>its open items]
    W --> M[Monthly: reliability review<br/>org-wide report]
    M -->|overdue P1| E[Escalate to director]
    M -->|done| V[Verify the fix worked]
    V --> C[Close in the postmortem]
```

1. **Tickets live in the owning team's normal tracker**, with a shared label (`postmortem`) and the incident ID. A separate "postmortem tracker" is where items go to die.
2. **Weekly**, each team reviews its open postmortem items in planning. Overdue P1 items are the first agenda point.
3. **Monthly**, a reliability review (30 minutes, chaired by an engineering director) looks at an automatically generated report across teams.
4. **Verification**: an item is done when the change is in production and there is evidence it works (the alert fired in a test, the game day passed, the CI check failed on a bad config). "Merged" is not done.
5. **Close in the postmortem**: update the action item table with the result. The postmortem status becomes "Action items closed" when the last one is.

## The monthly report

Generated from the tracker, not assembled by hand:

| Measure | Target | Northwind Ledger, last quarter (fictional) |
|---|---|---|
| P1 items closed within deadline | 90% | 84% |
| P2 items closed within the quarter | 75% | 61% |
| Median age of open P1 items | under 21 days | 17 days |
| Postmortems with all P1 and P2 items closed within 90 days | 80% | 70% |
| Repeat incidents (same contributing factor within 12 months) | 0 | 2 |

The repeat-incident count is the one that matters most. When a contributing factor shows up again, check whether its action item was closed: if it was, the fix did not work; if it was not, the process did not.

## Making room for the work

Action items compete with roadmap work, and roadmap work usually wins unless the rule is explicit. Options that work:

- **P1 items preempt the roadmap**, by policy, with the director as the only person who can defer them. Teams plan with 10% slack for this.
- **A reliability budget**: when a service has used its SLO error budget, the team spends the next sprint on reliability work, P2 items first.
- **Count them in planning**: open postmortem items are listed next to roadmap items in quarterly planning, with their cost of delay (see [tech debt guide 03](../tech-debt/03-scoring-by-cost-of-delay.md)).

## Signs the loop is broken

| Sign | Likely cause | Fix |
|---|---|---|
| Items with no owner after a week | Assigned to a team | Facilitator assigns a name before the meeting ends |
| P2 items repeatedly moved | No time made for them | Put them in quarterly planning with a cost of delay |
| Items "done" but incidents repeat | Closed on merge, not on evidence | Require verification evidence to close |
| Postmortems list 15 items | Everything suggested was accepted | Cap at about 6; the rest go to a backlog with P3 |
| Nobody reads the monthly report | Report is manual and late | Generate it from the tracker; review in a fixed meeting |

## Checklist

- [ ] Every item has an action with a done-condition, a type, a priority, one owner, a date and a ticket.
- [ ] Items live in team trackers with a shared label.
- [ ] Weekly team review and monthly organisation review are on the calendar.
- [ ] Items close on evidence that the fix works.
- [ ] Repeat incidents are counted and traced back to their action items.

Next: [incident metrics and their limits](06-incident-metrics-and-their-limits.md).
