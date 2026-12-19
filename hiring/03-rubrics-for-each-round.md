<!--
Guide: scoring rubrics for coding, system design, behavioural and leadership interview rounds.
Author: Animesh Kumar Dubey
-->

# Rubrics for coding, system design, behavioural and leadership rounds

Author: Animesh Kumar Dubey

A rubric turns "I liked how they thought" into "they named the failure case before writing the code". Without one, two interviewers watching the same performance often score it a point or more apart, and neither can say why. With one, the gap narrows and the debrief can talk about evidence. (Measure it yourself with the calibration exercise in [guide 04](04-debriefs-and-calibration.md).) Each rubric below uses the 1 to 4 scale from [guide 01](01-scorecards-by-level.md) and describes what a 3 (at level) looks like for a senior engineer, with notes on how the bar moves for other levels. Feedback is written on the [interview feedback template](templates/interview-feedback.md); see the [filled staff system design example](examples/feedback-staff-system-design.md).

## How to use a rubric

1. Take notes on what the candidate **said and did**, with times. Not adjectives.
2. After the interview, map each note to a competency.
3. Score each competency by finding the row that best matches the evidence. Score what you saw, not what you guess they could do.
4. Write the deciding evidence next to each score.
5. Submit before reading anyone else's feedback.

## Coding round

Format: a realistic task (extend a small library, fix and extend a service), 60 to 75 minutes, the candidate's own tools.

| Dimension | 1 | 2 | 3 (senior bar) | 4 |
|---|---|---|---|---|
| Problem understanding | Starts coding without understanding; misreads the task | Understands after hints | Asks clarifying questions; restates the task; identifies edge cases before coding | Finds an ambiguity the interviewer had not considered |
| Correctness | Does not work; cannot find why | Works for the happy path only | Handles edge cases (empty, duplicate, overflow, ordering) and writes tests that would catch them | Tests target the risky cases first; reasons about invariants |
| Code quality | Hard to follow | Readable but tangled | Clear names, small functions, fits the existing style | Leaves the code easier to change than they found it |
| Debugging | Random changes | Finds bugs with heavy hints | Forms hypotheses, uses output and tests to confirm | Fast, systematic, explains the root cause |
| Communication | Silent or unclear | Explains when asked | Explains choices and trade-offs as they go | Makes the interviewer's job easy; good collaborator |

Level shifts: for L3/L4, a 3 on correctness allows missing one edge case that the candidate fixes when it is pointed out. For staff, a 3 on code quality includes noticing how the design will age and saying so.

## System design round

Format: one open problem, 60 minutes, with planned follow-ups (a failure, a 10x spike, a migration).

| Dimension | 1 | 2 | 3 (senior bar) | 4 |
|---|---|---|---|---|
| Requirements and scope | Jumps to boxes | Lists features, no numbers | Clarifies functional and non-functional requirements; estimates load and data size | Finds the requirement that decides the design (consistency, a regulation) |
| Design | Boxes without data flow | Plausible design, unexplained choices | Coherent design with data model, APIs and data flow; choices justified | Simplest design that works; knows what to leave out |
| Trade-offs | None stated | States options without comparing | Compares two or three options on explicit criteria | Quantifies trade-offs (latency, cost, effort) |
| Failure handling | Assumes nothing fails | Mentions retries generically | Handles partial failure, timeouts, duplicates, with a clear state model | Designs for unknown outcomes; plans reconciliation and recovery |
| Operability | Not considered | Mentions monitoring | SLOs, alerts on symptoms, rollout and rollback | Migration plan with shadowing and cohorts |

Level shifts: for staff, a 3 requires finding the binding constraint and designing across team boundaries (who owns what, how it is migrated). Good follow-up material comes from real failure modes; the engineering-tutorials lessons on [the payment system](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/payment-system), [exactly-once messaging](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/messaging/exactly-once) and [back-pressure](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/messaging/back-pressure) each contain several.

## Behavioural round

Format: three or four structured questions from the bank, each with follow-up probes. Ask for one specific situation, then probe: what did you do, what did others do, what happened, what would you do differently?

| Dimension | 1 | 2 | 3 (senior bar) | 4 |
|---|---|---|---|---|
| Specificity | Hypotheticals ("I would...") | A real situation, vague on own role | Specific situation, clear about own actions versus the team's | Rich detail; numbers and outcomes |
| Collaboration | Blames others | Works with others when asked | Seeks out disagreement and resolves it with the people involved | Builds lasting working relationships across teams |
| Ownership | Waits to be told | Owns assigned work | Takes ownership beyond the assignment when it matters; follows through | Fixes the system, not only the instance |
| Learning | No reflection | Generic lessons | Specific lessons applied in a later situation | Changed how their team works as a result |
| Mentoring | No examples | Helped someone once | Regularly helps others grow; can name what changed for them | Built a mechanism that scales beyond them |

Example questions (with probes in the bank): "Tell me about a time you disagreed with a technical decision that went ahead anyway." "Tell me about the last time you helped someone on your team get better at something."

## Leadership round (staff and EM)

Format: a deep dive into a past project or period the candidate led, 45 to 60 minutes. The interviewer steers to decisions, alternatives and influence.

| Dimension | 1 | 2 | 3 (staff or EM bar) | 4 |
|---|---|---|---|---|
| Scope | One task | One project in one team | A problem spanning several teams, which they identified or shaped | An area of the organisation; changed its direction |
| Influence without authority | Relied on a manager's decision | Persuaded their own team | Changed another team's direction through writing, data and trust, more than once | Created a mechanism others now use to make such decisions |
| Judgement | Cannot explain choices | Explains what, not why | Explains why, the alternatives and what they gave up | Explains what they would do differently, convincingly |
| Developing others (EM) | No examples | Gave feedback when needed | Specific people they grew, with what changed; handled underperformance fairly | Grew leaders; their team outlasted them |
| Delivery (EM) | Surprised by delays | Reports status | Made trade-offs visible early; shipped predictably; said no when needed | Changed how planning works across teams |

## Writing the score down

Good: "System design 4: computed 185 payouts per second at month end, found bank rate limits were the constraint, proposed per-bank token buckets."

Bad: "System design 4: very strong, clearly senior+, great communicator."

The good version lets the debrief check the score; the bad one only lets it argue about the interviewer.

## Checklist

- [ ] Every question in the bank links to a rubric.
- [ ] Interviewers have read the rubric before the round, not after.
- [ ] Notes record behaviour and quotes, with times.
- [ ] Every score has deciding evidence written next to it.
- [ ] Feedback submitted within 24 hours and before reading others'.

Next: [debriefs and calibration](04-debriefs-and-calibration.md).
