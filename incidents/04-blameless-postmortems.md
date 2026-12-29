<!--
Guide: writing and running blameless postmortems, with a walk through the INC-3104 worked example.
Author: Animesh Kumar Dubey
-->

# Blameless postmortems

Author: Animesh Kumar Dubey

A postmortem exists to change the system so the same class of failure is less likely, caught sooner or hurts less. It fails when it becomes a search for the person who pressed the button, because people then stop telling you what they actually did and why. Template: [postmortem](templates/postmortem.md). Worked example: [INC-3104](examples/postmortem-inc-3104.md).

## What "blameless" means in practice

Blameless does not mean nobody is accountable. It means the postmortem explains **why the action made sense to the person at the time**, and fixes the conditions that made it make sense.

| Blaming | Blameless |
|---|---|
| "The engineer deployed a bad config without checking the pool size." | "The concurrency setting and the pool size live in different files, and nothing in review connects them. Staging had enough headroom to hide the problem." |
| "On-call took 40 minutes to find the cause." | "The deploy timeline did not show config changes, and the runbook's dashboard link was broken, so responders started with the database, the usual suspect." |
| "Root cause: human error." | "Contributing factors: shared pool, a risky change that looked routine, config skips canary, retries without jitter, slow alert and stale runbook." |

If a sentence would make the person involved defensive in the review meeting, rewrite it. If the honest answer to "why did they do that?" is "they were careless", ask one more "why": why was carelessness possible here, and why was it not caught?

## Contributing factors, not a root cause

Complex systems rarely fail for one reason. INC-3104 needed five conditions at once: a shared pool, a risky setting that looked like routine tuning, config that skips the canary, synchronised retries, and a slow alert with a stale runbook. Remove any one and the incident is smaller or does not happen. A single "root cause" picks one and leaves four in place.

For each factor, write: what it was, why it existed (often a reasonable choice at the time), and how it combined with the others.

```mermaid
flowchart LR
    F1[Shared pool for API<br/>and batch work] --> I((INC-3104<br/>94 minutes))
    F2[Workers above pool size<br/>looked like tuning] --> I
    F3[Config change<br/>skips canary] --> I
    F4[Retries without<br/>jitter or budget] --> I
    F5[Slow alert and<br/>broken runbook link] --> I
    F1 -.->|AI-1| W[Mitigate]
    F2 -.->|AI-2| X[Prevent]
    F3 -.->|AI-5| X
    F4 -.->|AI-4| X
    F5 -.->|AI-3| Y[Detect]
    F5 -.->|AI-6| Z[Process]
    subgraph KEY[Color key]
        direction TB
        k1[Contributing factor] ~~~ k2[Incident] ~~~ k3[Type of action item]
    end
    classDef factor fill:#fef3c7,stroke:#b45309,color:#111827
    classDef incident fill:#fee2e2,stroke:#b91c1c,color:#111827
    classDef action fill:#dcfce7,stroke:#15803d,color:#111827
    class F1,F2,F3,F4,F5,k1 factor
    class I,k2 incident
    class W,X,Y,Z,k3 action
```

## The sections that matter most

| Section | Most common weakness | What good looks like in INC-3104 |
|---|---|---|
| Impact | Vague ("some customers") | 212,000 of 558,000 calls; 41,300 payouts delayed 20 to 128 minutes; 71% of the error budget |
| Detection | Skipped | Customer ticket before our alert; a burn-rate alert would have fired 14 minutes earlier |
| Response | Only the fix, not the friction | Broken runbook link, invisible config change, only two people knowing the pause flag |
| Where we got lucky | Missing entirely | Not month-end; the expert was online; the database limit held |
| Action items | Many, vague, unowned | Six, each with a type, priority, owner, date and ticket |

"Where we got lucky" is the section people skip and should not. It lists the near-misses inside the incident, which are often the next incident.

## Process and timing

| Step | When | Who |
|---|---|---|
| Draft written | Within 3 working days of resolution | IC and the owning team's tech lead |
| Reviewed by people involved | Before the meeting | Everyone named in the timeline gets to correct their part |
| Review meeting | Within 5 working days | 30 to 45 minutes; facilitator who was not in the incident |
| Published | Within 1 working day of the meeting | To all of engineering |
| Action items tracked | Until closed | See [guide 05](05-action-items-to-done.md) |

Required for every SEV1 and SEV2. Optional for SEV3, but write a short one when the same SEV3 has happened three times: repetition is a signal.

## Running the review meeting

1. **Facilitator states the rule** at the start: we are here to understand the system, not to judge anyone; anything said here about individual actions stays about the system.
2. **Walk the timeline**, not the conclusion. Ask the people involved what they saw and what they thought at each decision point.
3. **Challenge the contributing factors**: is anything missing? Would fixing this one have prevented or shortened the incident?
4. **Agree the action items**: owner, date, priority. Fewer and finished beats many and open.
5. **Ask who else needs to hear this.** INC-3104's "config is code" lesson went to every team, because every team ships config.

Watch for the signs a meeting is turning into blame: questions starting "why didn't you...", senior people explaining what they would have done, silence from the person who made the change. The facilitator stops and reframes: "What would have had to be true for that to be the obvious thing to do?"

## Writing tips

- Write in the past tense and the passive only where the actor really does not matter; otherwise name roles ("the on-call engineer"), not people, in the analysis.
- Put numbers in every impact claim.
- Link evidence: graphs, queries, tickets.
- Keep it under 4 pages. Appendices can hold the full timeline.
- Use the patterns in engineering-tutorials, such as [bulkheads](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/bulkhead) and [retry with backoff](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/retry-backoff), to explain the fix to readers who do not know the system.

## Checklist

- [ ] Draft within 3 working days, review within 5.
- [ ] No sentence assigns fault to a person.
- [ ] Impact has numbers: duration, requests, customers, money, error budget.
- [ ] Detection and response friction described, not only the fix.
- [ ] At least three contributing factors considered.
- [ ] "Where we got lucky" filled in.
- [ ] Every action item has a type, owner, date and ticket.
- [ ] Shared beyond the owning team.

Next: [tracking action items to done](05-action-items-to-done.md).
