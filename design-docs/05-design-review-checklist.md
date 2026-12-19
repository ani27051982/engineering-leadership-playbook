<!--
Guide: reviewing a design for security, privacy, cost and operability, with the questions that find real problems.
Author: Animesh Kumar Dubey
-->

# The design review checklist

Author: Animesh Kumar Dubey

Most design reviews find problems in the areas the author knows least, and those are rarely the core algorithm. They are security, privacy, cost and operability: the concerns that belong to someone else until launch day, when they become the on-call engineer's. The [checklist template](templates/design-review-checklist.md) makes those four reviews explicit. The [filled example](examples/llm-gateway-review.md) shows it applied to the LLM gateway design.

## How to use it

- The **author** fills it in before sending the doc for review. About half of the "No" answers get fixed before a reviewer sees them.
- Each **concern reviewer** fills in their own section. Every "No" needs a note, and blocking comments must name the check.
- The **verdict** lists conditions with owners and dates. "Approve with conditions" is the most common outcome and the most useful one.

Budget: 45 to 90 minutes per reviewer for a 6-page doc.

## Security: questions that find real problems

| Check | The question behind it | What a weak answer looks like |
|---|---|---|
| New entry points are authenticated and authorised | If I call this API from inside the network with no credentials, what happens? | "It's internal" |
| Secrets in the secret store, rotated, not logged | Where is the key on disk, and when was it last rotated? | "It's in an environment variable" |
| Input validated at the boundary | What happens if a partner, a user or a model sends a 10 MB string, or a string with instructions in it? | "The client validates it" |
| Blast radius of a stolen credential | If this token leaks on a public paste site, what can the holder do and for how long? | "We would rotate it" (when? who notices?) |
| Dependencies reviewed | Which new libraries, images and vendors does this bring in? | Not listed |

For anything that calls a language model, add: model output is untrusted input. It must be validated like user input before it reaches a database query, a shell, a URL fetch or another model's prompt.

## Privacy

| Check | The question behind it |
|---|---|
| Personal data listed and classified | Which fields are personal data, and which are sensitive (bank details, health, government IDs)? |
| Data minimised | For each stored field: who reads it, and what breaks if we do not store it? |
| Retention and deletion automated | When a customer asks for deletion, which job deletes their rows in this system, and how do we prove it ran? |
| Third parties and regions | Does any personal data leave the region or go to a vendor? Under which agreement? |

The most common finding at Northwind Ledger is logs: request bodies logged at debug level in staging and then, through a config copy, in production.

## Cost

| Check | The question behind it |
|---|---|
| Estimated at today's load and at 3x | What does it cost per month now, and if traffic triples? Is any part super-linear? |
| Scales with a forecastable metric | Can Finance predict next year's bill from a business number (transactions, invoices, active sellers)? |
| Budget alert and owner | Who gets an alert when spend is 20% over forecast, and what can they turn off? |
| Build cost stated | Engineer-weeks, and which roadmap item moves to make room |

Cost surprises usually come from three places: cross-zone or cross-region data transfer, logs and metrics cardinality, and per-call vendor APIs with a retry loop in front of them.

## Operability

| Check | The question behind it |
|---|---|
| SLOs and dashboards before launch | What is the SLO, and can I see it on a dashboard today in staging? |
| Alerts on symptoms with runbooks | Which alert fires when a customer is hurt, and does it link a runbook? See [incident guide 02](../incidents/02-on-call-and-runbooks.md) |
| On-call has reviewed it | Has someone who will be paged read the design and the rollout? |
| Rollback tested, under 15 minutes | Has rollback been run in staging, and how long did it take? |
| Dependency failure described | For each dependency: timeout, retries, fallback, and what the user sees |

For the dependency question, the failure modes catalogued in the engineering-tutorials system design lessons are a good prompt list: [graceful degradation](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/graceful-degradation), [load shedding](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/scalability/load-shedding), [bulkheads](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/bulkhead) and [dead-letter queues](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/messaging/dead-letter-queues).

## Severity of findings

| Finding | Typical verdict |
|---|---|
| Unauthenticated entry point, personal data to an unapproved third party, no rollback | Changes needed (blocking) |
| Rotation not automated, retention undecided, no budget alert | Approve with conditions, due before launch |
| Dashboard missing, runbook draft only | Approve with conditions, due before the first cohort |
| Cost estimate only at today's load | Suggestion |

## Running a review meeting

If the review is synchronous, give it 45 minutes: 5 minutes of author context (no slides), 30 minutes walking the checklist sections where reviewers answered No, 10 minutes agreeing conditions. Reviewers read the doc beforehand; a meeting where people read the doc for the first time produces shallow comments.

## Checklist for the reviewer

- [ ] Read the Summary, Goals and Decision first, then the rest.
- [ ] Every "No" has a note.
- [ ] Every blocking comment names the check it relates to.
- [ ] Conditions have an owner and a due date.
- [ ] The verdict is written in the doc within two working days of the request.

Next: [worked examples](06-worked-examples.md).
