<!--
Guide: writing incident status updates people can act on, and keeping a timeline the postmortem can trust.
Author: Animesh Kumar Dubey
-->

# Status updates and timelines

Author: Animesh Kumar Dubey

Two documents are written during every SEV1 and SEV2: the status updates, for the people outside the incident, and the timeline, for the people who will learn from it afterwards. Both are cheap to write as you go and expensive to reconstruct later. Templates: [status update](templates/status-update.md) and [incident timeline](templates/incident-timeline.md). Worked examples: [update 2 of INC-3104](examples/status-update-inc-3104.md) and [the INC-3104 timeline](examples/timeline-inc-3104.md).

## Status updates

### Who reads them

| Reader | What they need | What they do with it |
|---|---|---|
| Support agents | A sentence to tell customers, and when to expect the next one | Answer tickets consistently |
| Account managers | Which customers are affected, and whether money is at risk | Call their largest customers before the customers call them |
| Executives | Severity, impact, whether it is getting better, and the next decision point | Decide whether to communicate externally |
| Other engineering teams | Whether their systems are involved, and whether to hold deploys | Stay out of the channel |

None of them need internal service names, hypotheses or stack traces.

### Cadence

| Severity | First update | Then | Final |
|---|---|---|---|
| SEV1 | Within 15 minutes of declaring | Every 30 minutes, even if nothing changed | When resolved, with a postmortem date |
| SEV2 | Within 30 minutes | Every 60 minutes | When resolved |
| SEV3 | At start | When status changes | When resolved |

"No change, next update at 10:45" is a good update. Silence is read as "they do not know what is happening", and it brings stakeholders into the incident channel, which slows the responders.

### Writing rules

1. **Lead with the customer.** "4 in 10 payout requests in the EU are failing" rather than "payout-service connection pool saturated".
2. **Say what you know, and say what you do not.** "We do not yet know the cause" is acceptable for the first update; a guess that turns out wrong is not.
3. **Numbers, with units and times in UTC.** "Since 09:04 UTC", "about 30,000 payouts delayed".
4. **State whether data or money is at risk**, every time, even when the answer is "no". It is the first question every executive asks.
5. **Give the next update time** and keep it.
6. **One author.** The comms lead writes; the incident commander approves the facts in under a minute.

| Weak | Strong |
|---|---|
| "We are investigating issues with payouts." | "Since 09:04 UTC about 4 in 10 payout API requests in the EU region are failing; payouts are delayed, none lost. Next update 10:15 UTC." |
| "The DB is overloaded, fix in progress." | "We have found the cause and are rolling back a configuration change; we expect errors to stop by 10:40 UTC." |
| "Resolved." | "Resolved at 11:20 UTC. All delayed payouts have been sent. A postmortem will be shared by 21 October." |

### Status levels

Use four words consistently: **Investigating** (impact confirmed, cause unknown), **Identified** (cause known, fix in progress), **Mitigated** (impact stopped, clean-up continues), **Resolved** (back to normal, no follow-up risk). Support and account managers learn what each one means for their customers.

## Timelines

### Why a scribe

Responders under pressure remember the last 20 minutes and forget the first 40. The postmortem's quality depends on the timeline, and the timeline depends on someone whose only job is to write it. For SEV1 and SEV2, the scribe is a named person; for SEV3, the on-call engineer keeps a rough log in the ticket.

### What goes in

Every line has a time (UTC), the event, who did it, and evidence: a graph, a log query, a command or a message link.

| Mark | Use it for | Example |
|---|---|---|
| **Decision** | Anything the IC decided, with the reason | "Decision: roll back the config and pause batch workers" |
| **Hypothesis** | What responders believed, including wrong beliefs | "Hypothesis: database primary overloaded" |
| (none) | Observations and actions | "Config rollback deployed" |

Wrong hypotheses are the most valuable lines in a timeline. In INC-3104, 13 minutes went on ruling out the database because the database is always the first suspect; that observation led to the action item that put config changes on the deploy timeline.

### Key timestamps

The timeline ends with six timestamps that feed the metrics in [guide 06](06-incident-metrics-and-their-limits.md):

```mermaid
flowchart LR
    A[Impact started<br/>09:04] --> B[Detected<br/>09:19]
    B --> C[Acknowledged<br/>09:25]
    C --> D[Declared<br/>09:29]
    D --> E[Mitigated<br/>10:38]
    E --> F[Resolved<br/>11:20]
```

"Impact started" is usually found afterwards, from graphs, and is often earlier than anyone thought. Record it honestly; a metric built on "detected" instead of "impact started" hides the detection gap, which is often the largest one.

### Tooling

A chat bot that turns messages starting with `!log` into timeline lines, with the poster and time, saves the scribe a lot of typing. Whatever the tool, export the timeline into the postmortem repository within one working day, before chat retention or memory loses it.

## Checklist for the comms lead

- [ ] First update inside the cadence window.
- [ ] Every update states customer impact, data or money at risk, and the next update time.
- [ ] No internal names, no unconfirmed causes.
- [ ] Next update posted on time, even with no change.
- [ ] Final update with the postmortem date.

## Checklist for the scribe

- [ ] Roles and every handover logged.
- [ ] Every decision and hypothesis logged, with time and evidence.
- [ ] Six key timestamps filled in.
- [ ] Timeline exported within one working day.

Next: [blameless postmortems](04-blameless-postmortems.md).
