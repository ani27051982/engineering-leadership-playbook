<!--
Guide: writing role scorecards for Engineer, Senior, Staff and Engineering Manager levels.
Author: Animesh Kumar Dubey
-->

# Scorecards by level

Author: Animesh Kumar Dubey

A scorecard is the contract between the hiring manager and the interview panel: what this person must accomplish in their first year, which competencies predict that, and what "at level" looks like for each. Written before the first interview, it stops the loop from drifting into "would I enjoy working with them?" and gives the debrief something to argue about other than impressions. Template: [scorecard](templates/scorecard.md). Worked example: [Senior Backend Engineer, Ledger Core](examples/scorecard-senior-engineer-ledger.md).

## Start from outcomes, not requirements

"Five years of experience with distributed systems" describes a CV. "Leads the cut-over of the 40 float accounts with zero balance differences" describes a job. Write three to five outcomes for the first year, each checkable at a 12-month review, then ask which competencies predict those outcomes. Years of experience and specific technologies rarely survive this test; they become nice-to-haves at most.

## The competency model

Northwind Ledger uses six competencies for engineers and five for engineering managers. Every scorecard picks four to six of them and weights them for the role.

| Competency | Engineer (L3/L4) | Senior (L5) | Staff (L6) |
|---|---|---|---|
| Coding and correctness | Writes working, tested code for well-defined tasks; asks for help at the right time | Writes production code that handles failure, concurrency and edge cases; reviews others' code for them | Sets patterns others follow; spots the class of bug, not just the instance |
| System design | Explains the design of components they work on | Designs a component end to end with explicit trade-offs, failure handling and rollback | Designs across several systems and teams; finds the constraint that decides the design |
| Operational ownership | Fixes issues with guidance; follows runbooks | On call for what they build; uses SLOs and metrics to decide | Shapes how a group of teams operates: SLOs, incident practice, reliability investment |
| Collaboration and influence | Works well within the team | Gets agreement with one or two neighbouring teams through written proposals | Changes the direction of teams they do not manage, repeatedly, through writing and trust |
| Mentoring | Helps peers informally | Raises the level of people around them; delegates growth opportunities | Grows senior engineers; builds mechanisms (reviews, guilds) that scale beyond them |
| Scope and ambiguity | Executes tasks within a project | Turns a loosely defined problem into a plan and delivers it | Finds the problems worth solving across a group of teams; says no to the rest |

### Engineering manager (M1/M2)

| Competency | At level for an EM |
|---|---|
| People development | Gives specific, regular feedback; has grown at least two people to the next level; handles underperformance early and fairly |
| Delivery | Plans with the team, makes trade-offs visible, ships predictably; can say what is late and why without surprises |
| Team health and hiring | Builds a team people want to stay in; runs structured hiring; uses data (attrition, engagement) without hiding behind it |
| Technical judgement | Understands the systems well enough to ask the right questions in design review and incidents; knows when not to decide |
| Cross-functional partnership | Works with product, design and other managers to set priorities; resolves conflicts directly |

## Levels are not a sliding scale of the same thing

The step from senior to staff is not "more design skill". It is a change of scope: from one system to several, from one team to many, from solving the problem to finding it. A scorecard that copies the senior one and adds "more experienced" produces staff hires who are excellent senior engineers and frustrated in the role.

| Signal | Senior | Staff |
|---|---|---|
| Typical story in interviews | "I designed and shipped X" | "I noticed teams A, B and C were all solving Y; I wrote a proposal, got agreement, and the platform now does it" |
| Influence | Through their own work and reviews | Through other people's work, without authority |
| Ambiguity | Takes a defined problem and makes a plan | Takes an undefined area and decides what the problems are |
| Failure mode when mis-levelled | Waits for direction | Is given a defined project and finds it too small |

## Weights and must-haves

- Weights add up to 100% and reflect the outcomes. A role on the money path weights correctness higher than a role on internal tooling.
- **Must-haves** are competencies where a score of 1 or 2 means no hire, whatever the other scores. Keep them to two or three.
- **Nice-to-haves** never reject a candidate on their own. If something truly is required, it is a must-have; say so and defend it.
- Specific languages, frameworks and domains are almost always nice-to-haves. A strong engineer learns a language in weeks; the scorecard should not filter them out in minutes.

## The scoring scale

| Score | Meaning |
|---|---|
| 4 | Above the level: clear, repeated evidence beyond what the level requires |
| 3 | At the level: clear evidence the person meets the bar |
| 2 | Below the level: some evidence, but gaps that matter for this role |
| 1 | Well below: little or contrary evidence |

There is no 2.5. A four-point scale forces a decision; a five-point scale fills up with 3s.

## Common mistakes

| Mistake | Effect | Fix |
|---|---|---|
| Scorecard written after interviews start | Interviewers test what they like | Approve the scorecard before the role opens |
| Ten competencies | Each round covers too much, shallowly | Four to six, weighted |
| Culture fit as a competency | Rewards similarity | Use "collaboration" with behaviours, see [guide 05](05-reducing-bias.md) |
| Same scorecard for every level | Mis-levelled hires | Write the level-specific "at level" column |
| Must-have list of eight | Nobody passes, or the list is ignored | Two or three must-haves |

## Checklist

- [ ] Three to five first-year outcomes, each checkable.
- [ ] Four to six competencies, weighted to 100%.
- [ ] "At level" described as observable behaviour for this level.
- [ ] Two or three must-haves, explicitly marked.
- [ ] Every competency covered by at least one round as primary.
- [ ] Approved by the hiring manager and the recruiter before the first interview.

Next: [designing the interview loop](02-designing-the-interview-loop.md).
