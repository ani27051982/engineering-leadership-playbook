<!--
Worked example of an interview loop plan: Senior Engineer, Ledger Core.
Author: Animesh Kumar Dubey
template: interview-loop
Fictional: the company, team and people are invented for teaching.
-->

# Interview loop: Backend Engineer, Senior

## Role and level

Scorecard: [Backend Engineer, Senior](scorecard-senior-engineer-ledger.md). Hiring manager: E. Castellanos. Recruiter: N. Fontaine. Debrief facilitator: a trained facilitator from another team, assigned per candidate.

## Rounds

| # | Round | Length | Interviewer pool | Format |
|---|---|---|---|---|
| 0 | Recruiter screen | 30 min | Recruiting | Video call: motivation, logistics, level expectations |
| 1 | Coding: ledger kata | 75 min | 9 trained interviewers from Ledger Core and Payouts | Candidate's own editor and tools, screen shared; extend a small posting library |
| 2 | System design: idempotent payouts | 60 min | 6 staff engineers | Shared whiteboard; design a payout API that never pays twice |
| 3 | Operations deep dive | 45 min | 5 SREs and senior on-call engineers | Discussion of a system the candidate ran, then a short incident scenario |
| 4 | Behavioural | 45 min | 8 engineering managers outside the team | Structured questions from the bank, version 4 |
| 5 | Hiring manager | 30 min | E. Castellanos | Role, team, the candidate's questions |

## Signal map

| Competency | Coding | System design | Operations | Behavioural | Hiring manager |
|---|---|---|---|---|---|
| Coding and correctness | P | S | | | |
| System design | | P | S | | |
| Operational ownership | | S | P | | |
| Collaboration and influence | S | | | P | |
| Mentoring | | | | P | S |

In the system design round, coding and correctness means the candidate's reasoning about idempotency and ordering, not code.

## Logistics

Total candidate time: 4 hours 45 minutes, of which the recruiter screen is 30. The other 4 hours 15 are spread over two days, never more than 3 hours on one day: rounds 1 to 3 on day one, rounds 4 and 5 on day two. Accommodations (extra time, written questions in advance, breaks) offered in the invitation and granted without justification. Tools: in the coding round, the candidate uses their own editor and any assistant they normally use, and tells the interviewer what they are using; in other rounds no tools are needed. Feedback is due within 24 hours of each round; the debrief is held within 2 working days of the last round.

## Candidate experience

The invitation explains every round, what we look for in each, and that AI assistants are allowed in the coding round. Candidates get a one-page guide to the ledger domain so that domain knowledge is not tested by surprise. The recruiter tells them the decision within 3 working days of the last round, and every candidate who reaches round 1 is offered a 15-minute feedback call.
