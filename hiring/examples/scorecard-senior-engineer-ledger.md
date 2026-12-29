<!--
Worked example of a role scorecard: Senior Engineer, Ledger Core team.
Author: Animesh Kumar Dubey
template: scorecard
Fictional: the company, team and role are invented for teaching.
-->

# Scorecard: Backend Engineer, Senior

## Role

| Field | Value |
|---|---|
| Team | Ledger Core: the posting engine, the journal and balance projections |
| Level | Senior (L5) |
| Hiring manager | E. Castellanos |
| Why now | The journal migration (design doc approved in March) needs a second senior engineer to own projections and the nightly correctness check |

## Outcomes for the first year

1. Owns the balance projections in production: on call for them, and the projection lag SLO (p99 under 1 second) is met for two consecutive quarters.
2. Leads the cut-over of the 40 float accounts to the journal, with zero balance differences in the nightly comparison.
3. Writes and gets approved at least one design doc or ADR that another team adopts.
4. Mentors one mid-level engineer to the point where they run a cohort rollout step alone.

## Competencies

| Competency | What "at level" looks like for this role | Weight |
|---|---|---|
| Coding and correctness | Writes production code with tests that catch the money bugs (idempotency, rounding, ordering); reviews others' code for the same | 25% |
| System design | Designs a component with explicit consistency, failure and rollback behaviour; quantifies trade-offs | 25% |
| Operational ownership | Has been on call for a system they built; uses metrics and SLOs to make decisions | 20% |
| Collaboration and influence | Gets agreement across one or two teams through written proposals and review | 15% |
| Mentoring | Raises the level of people around them through review, pairing and delegation | 15% |

## Must-haves and nice-to-haves

**Must-haves:**

- Coding and correctness at 3 or above: this team handles money.
- System design at 3 or above, including a credible rollback plan.
- Operational ownership at 3 or above: the role is on call from month three.

**Nice-to-haves:**

- Experience with event sourcing, ledgers or payments.
- PostgreSQL internals (partitioning, locking, replication).
- Experience with the team's main language; we hire for engineering, not for one language.

## Interview coverage

| Round | Interviewer | Competencies it covers (primary, secondary) |
|---|---|---|
| Coding: ledger kata (75 min) | Trained coding interviewer from Ledger Core or Payouts | Coding and correctness (P); Collaboration (S) |
| System design: idempotent payouts (60 min) | Staff engineer | System design (P); Operational ownership (S); Coding and correctness (S) |
| Operations deep dive (45 min) | SRE or senior on-call engineer | Operational ownership (P); System design (S) |
| Behavioural (45 min) | Engineering manager from another team | Collaboration and influence (P); Mentoring (P) |
| Hiring manager (30 min) | E. Castellanos | Mentoring (S); questions from the candidate |
