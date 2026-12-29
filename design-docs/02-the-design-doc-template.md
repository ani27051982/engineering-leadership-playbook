<!--
Guide: how to fill in each section of the design doc template, and what reviewers look for.
Author: Animesh Kumar Dubey
-->

# The design doc template, section by section

Author: Animesh Kumar Dubey

The [template](templates/design-doc.md) has nine required sections. `tools/check_templates.py` fails the build if a filled-in example drops one or leaves a `{{ hint }}` behind, so the structure stays the same across teams and a reviewer always knows where to look. This guide says what goes in each section, what good looks like, and the mistakes that cost the most review rounds.

## The header table

Name reviewers per concern (security, data, the on-call owner, the teams whose contracts change), not "the platform team". A doc reviewed by "everyone" is reviewed by nobody. Put a decision date and say what slips if it is missed; without one, reviews drift for weeks.

## Summary

Five sentences: problem, proposal, main trade-off, cost, date. Write it last. A reviewer who reads only the Summary and the Decision should be able to predict 80% of the doc.

Bad: "This doc proposes improvements to the posting engine's scalability."
Good: "The 40 float accounts cap posting throughput at 900 per second per account; we propose an append-only journal with projected balances, which removes the cap at the cost of up to 5 seconds of balance staleness and about 3,100 a month."

## Context

The section reviewers skip if it is vague and read twice if it has numbers. Include:

- Traffic, data size, latency and error rates, with the dashboard link and the time window.
- Incidents, with their IDs and cost (hours, customers, money).
- What has been tried before and why it did not work.
- Who is hurting: which team, which customer segment, how often.

If you cannot find a number, write "unknown" and how you will find out. Do not write "high" or "a lot".

## Goals and non-goals

Every goal needs a metric and a target that can be checked after launch. "Improve reliability" is not a goal; "posting availability at 99.95% over 30 days, from 99.81%" is.

Non-goals are the most underrated section. List what a reasonable reader might expect you to do and you will not: other regions, other teams' use cases, the rewrite of the adjacent component. A clear non-goal ends a review thread before it starts.

| Weak | Strong |
|---|---|
| Make it faster | p99 below 120 ms at 4,000 requests per second, measured by the load test in the repo |
| Support more customers | 3x today's peak with the current instance class, without manual sharding |
| Reduce cost | Cut the model provider bill from 31,000 to under 24,000 a month by Q4 |
| Non-goal: (none listed) | Non-goal: multi-region writes. The ledger stays single-writer in one region |

## Options considered

At least three options, always including the smallest change or "do nothing", compared on the same criteria in one table. Reviewers trust a doc that shows its author took the alternatives seriously; they distrust one where the losing options have one line each.

Good criteria are the ones that decided the outcome: meets the goals, effort, run cost, operational risk, reversibility, team familiarity. Put effort in engineer-weeks and cost in money per month, not "high" and "low".

Diagrams: one Mermaid flowchart per option is usually enough. Draw the data flow, not the org chart.

## Decision

Name the option, the two or three criteria that decided it, and what you gave up. "We give up read-your-own-write on float balances" is the sentence reviewers need to see, because it is the one that surprises someone in six months.

If the decision is hard to reverse, record it as an ADR (see [guide 03](03-adrs-and-the-adr-log.md)) and link it. The design doc goes stale; the ADR is the durable record.

## Risks

A table with likelihood, impact, mitigation and an owner. Every risk without an owner is a risk nobody will watch. Three to seven risks is normal; one risk means you have not looked, twenty means you have not prioritised.

Common risks reviewers expect to see:

- Data migration correctness (how you will prove the new data equals the old).
- Load during the transition (dual writes double the write path).
- Dependencies on other teams' roadmaps.
- The on-call team's ability to operate the new thing at 03:00.

## Rollout

Phases with entry and exit criteria, the metric that stops the rollout, how to roll back and how long that takes. The rollout section is where most production incidents in new systems are prevented or caused.

A good rollout has:

| Element | Example |
|---|---|
| Dark launch or shadow phase | Write to both paths, compare nightly, read from the old one |
| Cohorts | 1%, 10%, 50%, 100%, each held 48 hours |
| A stop condition | p99 above 150 ms or any balance difference |
| A rollback time | Flag flip, under 1 minute, no data loss because the old path is still written |
| A clean-up date | Stop dual writes two months after 100%, drop the old table a month later |

The [strangler fig lesson](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/patterns/strangler-fig) shows shadow traffic, per-cohort routing and rollback on SLO burn rate as runnable code.

## Cost

Three numbers: build (engineer-weeks), run (money per month at today's load and at 3x), and the cost of not doing it. Finance reviewers read only this section, so make it stand alone. Include on-call load: a new service that pages twice a month costs its team real sleep.

## Open questions

Each question with an owner and a date. A doc can be approved with open questions as long as none of them could change the decision; say which ones could.

## Review rounds: what to expect

| Round | Length | Who | What you change |
|---|---|---|---|
| One-pager | 1 to 2 days | 2 people | Whether to write the doc at all |
| First draft | 3 to 5 working days | Named reviewers | Options, goals, risks |
| Second draft | 2 to 3 working days | Reviewers with blocking comments | Decision, rollout, cost |
| Approval | One meeting or async sign-off | Decider | Nothing, ideally |

More than three rounds usually means the decider was not involved early or the goals were not agreed. Go back to the goals rather than polishing the options.

## Checklist before sending for review

- [ ] Summary is five sentences or fewer and states the cost.
- [ ] Every goal has a metric, a target and a way to measure it.
- [ ] At least two non-goals.
- [ ] Three options, including the smallest change, compared on the same criteria.
- [ ] Every risk has an owner.
- [ ] Rollout has a stop condition and a rollback time.
- [ ] Cost has build, run and cost-of-not-doing-it.
- [ ] No `{{ hint }}` left; `make check` passes if the doc lives in this repository.
- [ ] The design review checklist ([guide 05](05-design-review-checklist.md)) has been self-applied.

Next: [ADRs and the ADR log](03-adrs-and-the-adr-log.md).
