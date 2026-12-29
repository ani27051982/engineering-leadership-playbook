<!--
Worked example of interview feedback: a staff-level system design round.
Author: Animesh Kumar Dubey
template: interview-feedback
Fictional: the company, candidate and interviewer are invented for teaching.
-->

# Feedback: C-0412, system design (staff)

## Round

| Field | Value |
|---|---|
| Candidate | C-0412 |
| Level assessed | Staff (L6) |
| Interviewer | H. Sørensen |
| Date | 6 November |
| Tools allowed | Shared whiteboard; candidate may look things up and say so |

## What I asked

System design question SD-07 v3: "Design the payout scheduler for a marketplace platform. 1.2 million sellers, payouts daily or weekly, multiple currencies, banks with cut-off times. A payout must never be sent twice." Follow-ups used: a bank API that times out after accepting the request; a 10x spike at month end; how to migrate from the current cron-based scheduler.

## Evidence

- 0 to 8 min: asked about volumes, cut-off times, which banks support idempotency keys, and whether partial payouts are allowed. Wrote down assumptions: about 400,000 payouts on a weekday, 4 million at month end. (System design)
- 8 to 20 min: proposed a scheduler that writes payout intents to a table with a unique key of seller, period and currency, and a dispatcher that sends them. Stated "the unique key is what makes a double payout impossible at our side; the bank side needs its own key". (System design, correctness)
- 20 to 30 min: on the bank timeout follow-up, said the dispatcher must not retry blindly; proposed an "unknown" state, a status query to the bank, and reconciliation against the bank's daily file. Named the failure: "if the status API is also down, we hold the payout and page, we do not resend". (Operational ownership)
- 30 to 42 min: for the month-end spike, computed that 4 million payouts over a 6-hour window is about 185 per second, found the bank rate limits (assumed 50 per second per bank) were the bottleneck, and proposed per-bank queues with token buckets and earlier start times. (System design)
- 42 to 52 min: migration: proposed running the new scheduler in shadow mode, comparing its planned payouts with the cron job's for two cycles, then moving one currency at a time. Mentioned that the finance team would need a report on differences. (Collaboration, operational ownership)
- 52 to 58 min: when asked what they would delegate if leading the project, split it into three workstreams and said which one they would keep (bank integration and reconciliation, "because that is where the money risk is"). (Scope and ambiguity)
- Did not discuss data retention or personal data in payout records until prompted; then gave a reasonable answer. (Minor gap)

## Scores

| Competency | Score (1-4) | The evidence that decided the score |
|---|---|---|
| System design | 4 | Quantified the month-end load and found the real bottleneck (bank rate limits); clear state machine with an unknown state |
| Coding and correctness | 4 | Refused blind retries; status query plus reconciliation; explicit hold-and-page when uncertain |
| Operational ownership | 3 | Strong on failure handling and migration; did not mention alerting or SLOs unprompted |
| Scope and ambiguity | 3 | Sensible workstream split and ownership choice; limited evidence in a 60-minute design round |

## Recommendation

Yes for staff. The design was correct where it matters most (no double payouts, a safe unknown state, reconciliation) and the candidate quantified load rather than asserting scale. The gaps (observability, privacy) were covered only when prompted. That is acceptable at senior, but a staff engineer should raise them unasked, so this is a Yes rather than a Strong yes. I would like the behavioural and leadership rounds to probe influence across teams, which this round could not cover.
