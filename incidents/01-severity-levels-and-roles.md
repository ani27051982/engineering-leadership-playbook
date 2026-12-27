<!--
Guide: incident severity levels and the roles that run an incident.
Author: Animesh Kumar Dubey
-->

# Severity levels and incident roles

Author: Animesh Kumar Dubey

An incident goes wrong in two predictable ways: nobody is in charge, or everybody is. Severity levels decide how much of the organisation an incident is allowed to interrupt; roles decide who does what once it has. Both must be agreed before the incident, because during one nobody has time to negotiate.

## Severity levels

Severity is about **customer and business impact**, not about how hard the technical problem is. A one-line config mistake that stops payouts is a SEV1; a fascinating kernel bug on one batch node is a SEV4.

| Level | Definition (any one is enough) | Examples at Northwind Ledger | Response |
|---|---|---|---|
| SEV1 | Money lost, duplicated or wrong for customers; a core API (postings, payouts) down in a region, meaning more than half of its requests fail; a confirmed security breach or personal data exposure | Payouts sent twice; ledger writes failing in a region | Page incident commander and on-call immediately; status updates every 30 minutes; executive informed within 30 minutes; postmortem required |
| SEV2 | A core API degraded in a region (errors from 1% up to half of the requests, or latency SLO missed by 2x); payouts delayed by more than 30 minutes; one large customer fully down | INC-3104: 38% errors for 94 minutes in one region (SEV2 because no money was lost and more than half of the calls still worked) | Page on-call; incident commander assigned; updates every 60 minutes; postmortem required |
| SEV3 | A non-core feature broken; core API degraded for a small share of customers with a workaround | Statement exports failing; dashboard delays | Handled by on-call in working hours; update at start and end; postmortem optional |
| SEV4 | No customer impact yet, but a risk if left (a disk at 85%, a failing backup, a near miss) | One replica lagging; certificate expiring in 10 days | Ticket, fixed in normal work |

```mermaid
flowchart TD
    A[Something is wrong] --> B{Money lost, duplicated<br/>or wrong? Security breach?}
    B -- yes --> S1[SEV1]
    B -- no --> C{More than half of a core API's<br/>requests failing in a region?}
    C -- yes --> S1
    C -- no --> D{Core API degraded,<br/>payouts late over 30 min,<br/>or a large customer down?}
    D -- yes --> S2[SEV2]
    D -- no --> E{Customer impact<br/>right now?}
    E -- yes --> S3[SEV3]
    E -- no --> S4[SEV4]
```

Rules for using the ladder:

1. **When in doubt, go higher.** Downgrading a SEV1 after 10 minutes costs a few interrupted people. Upgrading a SEV3 after an hour costs customers.
2. **Severity can change**, and every change is logged with a time and a reason.
3. **Anyone can declare an incident.** A new engineer who declares a SEV2 that turns out to be a SEV4 is thanked, not corrected.
4. **Severity sets the process, not the blame.** A SEV1 caused by one typo gets the same blameless treatment as any other.

## Roles

Separate the people who fix the problem from the people who run the response. The most common failure in a SEV1 is the most senior engineer acting as commander, investigator and comms at once.

| Role | Does | Does not |
|---|---|---|
| **Incident commander (IC)** | Owns the response: sets priorities, assigns work, makes decisions (roll back, page more people, escalate severity), keeps time, ends the incident | Debug. If the IC starts reading logs, they hand over command first |
| **Comms lead** | Writes status updates on the cadence, answers stakeholders, keeps account managers and executives out of the incident channel | Speculate. Updates contain only what the IC has confirmed |
| **Scribe** | Keeps the timeline: events, decisions, hypotheses, with times and evidence links | Filter. Wrong hypotheses go in the log too; they matter for the postmortem |
| **Subject experts** | Investigate and fix, report findings to the IC | Take actions that change production without the IC knowing |
| **Executive liaison** (SEV1 only) | One senior leader who receives updates and handles customer and board conversations | Join the bridge to ask for estimates |

For SEV3 and SEV4, the on-call engineer holds all roles. For SEV2, IC and comms must be different people. For SEV1, all four core roles must be filled by different people within 15 minutes.

### The incident commander's first ten minutes

1. Say "I am the incident commander" in the channel and on the bridge.
2. Confirm or set the severity.
3. Assign comms lead and scribe by name.
4. State the current understanding in two sentences and the first three actions, each with an owner.
5. Set the time of the next check-in (15 minutes for SEV1).

### Handover

An IC hands over after 3 hours, at the end of their working day, or when they need to debug. Handover is explicit: the outgoing IC posts a summary (state, open actions, owners, next update time), the incoming IC replies "I have command", and the scribe logs it. Silent handovers create two commanders or none.

## Who can be an incident commander

At Northwind Ledger, ICs come from a trained rotation of about 20 engineers and managers across teams, not only SREs. Training is a 2-hour session, two shadowed incidents and one game day as IC. Being an IC is a skill in running a room, not in knowing the system; a good IC from another team is better than a distracted expert from the affected one.

## Severity and roles in numbers

A year of incidents at Northwind Ledger (fictional, for scale):

| Level | Count | Median time to mitigate | Share with a postmortem |
|---|---|---|---|
| SEV1 | 4 | 52 minutes | 100% |
| SEV2 | 23 | 71 minutes | 100% |
| SEV3 | 140 | 3.5 hours | 18% |
| SEV4 | about 600 tickets | n/a | 0% |

If you have more SEV1s than this per 100 engineers, your definitions may be too broad; if you have none, they may be too narrow or people may be avoiding declaring.

## Checklist

- [ ] Severity definitions written in customer and business terms, with examples from your own systems.
- [ ] Response for each level: who is paged, update cadence, postmortem rule.
- [ ] A trained IC rotation with at least 8 people, so nobody is IC more than once a month.
- [ ] Comms lead and scribe roles known to every on-call engineer.
- [ ] Handover procedure practised in a game day.

Next: [on-call and runbooks](02-on-call-and-runbooks.md).
