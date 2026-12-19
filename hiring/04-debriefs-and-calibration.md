<!--
Guide: running hiring debriefs that decide on evidence, and calibrating interviewers over time.
Author: Animesh Kumar Dubey
-->

# Debriefs and calibration

Author: Animesh Kumar Dubey

The debrief is where a loop's evidence becomes a decision, and where it is most easily lost. The loudest or most senior voice speaks first, others adjust, and a 4-3-3-2 panel becomes a confident yes or no within ten minutes. A structured debrief keeps the evidence on the table. Calibration, done quarterly, keeps interviewers' scales aligned between debriefs. Template: [debrief](templates/debrief.md). Worked example: [debrief for C-0412](examples/debrief-c-0412.md).

## Before the debrief

- Every interviewer submits written feedback within 24 hours, **before seeing anyone else's**. The recruiting system hides others' feedback until yours is in.
- The facilitator copies scores into the debrief table before the meeting.
- The facilitator is trained and is **not the hiring manager**. The hiring manager has the most at stake (an open role, a team waiting) and the most influence.

## Running the debrief

Thirty minutes for most candidates, forty-five for staff and above.

```mermaid
flowchart TD
    A[Scores on screen<br/>before anyone speaks] --> B[Facilitator picks the<br/>largest disagreement]
    B --> C[Each interviewer: evidence<br/>for their score, 2 min]
    C --> D{Scores change?}
    D -- yes --> E[Record the change<br/>and the evidence]
    D -- no --> F[Record both positions]
    E --> G{More disagreements?}
    F --> G
    G -- yes --> B
    G -- no --> H[Check must-haves<br/>against the scorecard]
    H --> I[Hiring manager decides<br/>in the room or within 24 h]
```

Rules:

1. **Scores first, on screen.** Nobody gives a verbal summary before the table is visible.
2. **Start with the largest disagreement**, not with the strongest opinion. Agreement takes no time; disagreement is where the information is.
3. **Evidence, not adjectives.** The facilitator interrupts "they seemed junior" with "what did they say or do?"
4. **Junior interviewers speak before senior ones** within each topic.
5. **Score changes are allowed and recorded with the reason.** Changing a score because new evidence was presented is good; changing it because a senior person disagreed is not.
6. **Must-haves are checked explicitly** against the scorecard. A must-have at 2 is a no regardless of the average.
7. **The decider and the decision are written down.** If the decision differs from the panel's majority, the reason is written in the debrief record.

## Decision rules

| Situation | Typical outcome |
|---|---|
| All must-haves at 3+, average 3+ | Hire |
| A must-have at 2 or below | No hire at this level; consider the level below if the scorecard for that level is met |
| Mixed scores on a non-must-have | Hire if weights favour it; record the risk and how onboarding will address it |
| Strong disagreement with evidence on both sides | Optional extra round on that competency only, with a different interviewer; never a whole new loop |
| "Not sure" from everyone | No hire; uncertainty with a full loop is information |

The C-0412 example shows the hardest case: the panel majority said yes at staff, the must-have (influence across teams) had one example where the level guide asks for repeated evidence, and the decision was an offer at senior with a written path to staff. That is a good outcome when it is explained honestly to the candidate.

## Down-levelling and up-levelling

Level is decided against the scorecard for each level, not by subtracting points. Write down which level's must-haves were met. Candidates offered a lower level than they applied for should hear the specific evidence and what would demonstrate the higher level; vague explanations are where down-levelling feels arbitrary and offers are declined.

## Calibration

Calibration keeps "a 3" meaning the same thing across interviewers and over time.

### Quarterly calibration session (60 minutes per round type)

1. Pull the last quarter's feedback for one round type (for example, system design).
2. Show each interviewer's score distribution. Look for interviewers who give mostly 4s or mostly 2s compared with the pool.
3. Read three anonymised feedback forms aloud, without scores. Everyone scores them independently, then compare. Discuss the rows where scores differ by more than one point.
4. Agree rubric changes, retire questions that no longer separate candidates, and note interviewers who need shadowing.

### Measures to watch

| Measure | Healthy | Investigate when |
|---|---|---|
| Share of 4s per interviewer | Within 10 points of the pool average | An interviewer gives twice the pool's rate of 4s or 1s |
| Inter-rater agreement in calibration exercises | Most scores within one point | Two or more points apart on the same evidence |
| Offer acceptance rate | 70% to 85% | Below 60%: the process or the offer is the problem |
| Pass rate by round | Each round rejects some candidates | A round where everyone passes gives no signal |
| Pass rate by group | Similar across groups | Large gaps; see [guide 05](05-reducing-bias.md) |
| 12-month performance of hires vs interview scores | Positive relationship | No relationship: the loop is not measuring the job |

The last measure is the real test of a loop, and the hardest to collect. Even a rough comparison once a year (hires who scored 4 in system design: how did their first design docs go?) beats none.

## Anti-patterns

| Anti-pattern | Fix |
|---|---|
| Hiring manager speaks first | Facilitator speaks first, scores on screen |
| "I'd fight for this candidate" as an argument | Ask for the evidence behind the fight |
| Debrief takes place days later from memory | Feedback in 24 hours; debrief within 2 working days |
| Re-running the loop until someone says yes | Maximum one extra round, on one competency |
| No record of why a decision differed from the panel | Written reason in the debrief record, always |

## Checklist

- [ ] Feedback submitted independently, before the debrief.
- [ ] Facilitator is trained and is not the hiring manager.
- [ ] Scores shown first; discussion starts with the largest disagreement.
- [ ] Must-haves checked explicitly.
- [ ] Decision, decider and reasons written down.
- [ ] Quarterly calibration per round type, with distributions and a scoring exercise.

Next: [reducing bias](05-reducing-bias.md).
