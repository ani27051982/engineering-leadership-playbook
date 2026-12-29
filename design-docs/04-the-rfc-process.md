<!--
Guide: running a request-for-comments process for cross-team decisions, and review etiquette.
Author: Animesh Kumar Dubey
-->

# The RFC process and review etiquette

Author: Animesh Kumar Dubey

An RFC (request for comments) is a design doc with a wider audience and a fixed timetable. Use it when a decision affects several teams or the whole engineering organisation: a new primary language, a shared platform, a change to how every service authenticates. Team-level designs do not need it; the overhead is about three weeks of calendar time.

## When to use an RFC

| Situation | Process |
|---|---|
| Change inside one team's systems | Team review of the design doc |
| Change to a contract between two or three teams | Design doc reviewed by those teams' tech leads |
| Change that every team must adopt, or that spends more than 6 months of engineering time | RFC |
| Reversal of an org-wide decision | RFC that supersedes the original |

## The process

```mermaid
flowchart LR
    A[Draft<br/>author + sponsor] --> B[Shepherd review<br/>2 to 3 days]
    B --> C[Open comment period<br/>10 working days]
    C --> D{Blocking comments<br/>resolved, or listed<br/>for the deciders?}
    D -- no --> E[Revise]
    E --> C
    D -- yes --> F[Final comment period<br/>3 working days]
    F --> G[Decision meeting<br/>30 minutes]
    G --> H[Accepted: ADR written]
    G --> I[Rejected: reasons recorded]
    G --> J[Postponed: revisit date set]
```

| Step | Who | Exit criterion |
|---|---|---|
| Draft | Author, with a sponsor (a staff engineer or director who will argue for it) | Template complete, `make check` green |
| Shepherd review | One experienced reviewer assigned by the architecture group | Doc is clear enough for a wide audience; no obvious gaps |
| Open comment period | Anyone in engineering | 10 working days have passed, every comment has a reply |
| Final comment period | Everyone, announced in the engineering channel | No new blocking concern raised in 3 days |
| Decision | The deciders named in the header (usually the architecture group plus the affected directors) | Decision recorded with reasons |

Timetable at Northwind Ledger: about 15 working days from shepherd review to decision. RFCs that take longer than 30 working days are almost always stuck on an unstated disagreement about goals; the shepherd's job is to name it.

## Roles

- **Author** writes and revises, replies to every comment, and keeps a changelog at the top of the doc.
- **Sponsor** is senior enough to commit people and money if the RFC is accepted. An RFC with no sponsor is a wish.
- **Shepherd** keeps the process moving, summarises long threads, and calls out when a thread has become a different decision.
- **Deciders** are named in advance. If the people who decide are not known before the comment period, the period is theatre.

## Review etiquette for reviewers

Label every comment so the author knows what to do with it:

| Label | Meaning | Author must |
|---|---|---|
| **blocking:** | I cannot approve unless this changes. State which goal, risk or checklist item it relates to | Change the doc or convince the reviewer; unresolved ones go to the deciders |
| **question:** | I do not understand | Answer in the doc, not only in the thread |
| **suggestion:** | Consider this; your call | Reply, accept or decline |
| **nit:** | Wording, typos, formatting | Fix or ignore; never debate |
| **praise:** | This part is good and should stay | Nothing |

Rules:

1. **Review the doc, not the author.** "This misses the replica lag case" rather than "you forgot replica lag".
2. **A blocking comment names the criterion.** "Blocking: rollback (operability checklist) is not possible after week 10" is actionable. "Blocking: I don't like this" is not.
3. **Offer an alternative or a question, not just an objection.**
4. **Comment within the period.** Concerns raised after the final comment period are only accepted if they are new facts, not new opinions.
5. **Respect the non-goals.** "Why doesn't this also solve X?" is answered by the non-goals section; if you think X must be a goal, say that as a blocking comment on the goals.
6. **Cap your comments.** More than 15 comments from one reviewer usually means a conversation is needed. Book 30 minutes instead.

## Review etiquette for authors

1. Reply to every comment, even nits ("fixed").
2. Move answers into the doc. A thread is invisible to the next reader.
3. Keep a changelog at the top: "v3: added the cohort rollout after T. Brandt's blocking comment".
4. Do not resolve someone else's blocking comment; ask them to.
5. When two reviewers disagree, put both positions in the doc and let the deciders choose; do not pick the more senior one by default.

## The decision meeting

Thirty minutes, agenda fixed:

1. Shepherd summarises the open blocking comments (5 minutes).
2. Each blocking reviewer states their concern in one minute; the author replies (15 minutes).
3. Deciders decide: accept, accept with conditions, reject, or postpone with a date (10 minutes).

Every outcome is written in the doc's status block within one working day. Accepted RFCs produce an ADR in the affected repositories ([guide 03](03-adrs-and-the-adr-log.md)).

## Anti-patterns

| Anti-pattern | Signal | Fix |
|---|---|---|
| Design by committee | Every comment accepted; the doc grows by 40% per round | Author and sponsor decide what to decline, and say why |
| Silent approval | Comment period ends with no comments | Shepherd asks three named people for a review before the period closes |
| Pocket veto | A senior person says "I have concerns" without writing them | Concerns not written in the period do not block |
| Endless RFC | More than 30 working days | Shepherd names the unstated disagreement; deciders rule on goals first |
| Decided before the RFC | Implementation already merged | Call it a design record, not an RFC |

## Checklist for the shepherd

- [ ] Sponsor and deciders named before the comment period opens.
- [ ] Comment period announced with an end date.
- [ ] Long threads summarised in the doc.
- [ ] Every blocking comment resolved or listed for the deciders.
- [ ] Decision recorded within one working day of the meeting.
- [ ] ADRs written in the affected repositories.

Next: [the design review checklist](05-design-review-checklist.md).
