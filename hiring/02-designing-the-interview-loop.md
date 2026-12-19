<!--
Guide: designing an interview loop that covers every competency once as primary, respects the candidate's time, and produces comparable evidence.
Author: Animesh Kumar Dubey
-->

# Designing the interview loop

Author: Animesh Kumar Dubey

An interview loop is a measurement instrument. Each round should measure a small number of competencies well, and the loop as a whole should measure every competency on the scorecard at least twice, once as the main focus. This guide covers the structure, the signal map, timing and candidate experience. Template: [interview loop](templates/interview-loop.md). Worked example: [Senior Backend Engineer loop](examples/interview-loop-senior-engineer.md).

## Principles

1. **Every round has a purpose on the scorecard.** If a round's competencies are already covered elsewhere, drop it.
2. **Each competency is primary in one round and secondary in another.** Two independent readings beat one long one.
3. **Same questions, same rubric, for every candidate at a level.** Comparable evidence is the whole point.
4. **Respect the candidate's time.** Every extra hour of interviewing loses candidates who have other offers, and those are disproportionately the strong ones.
5. **Interviewers are trained.** At least one shadowed and one reverse-shadowed interview before interviewing alone.

## Loops by level

| Level | Rounds | Total time | Typical rounds |
|---|---|---|---|
| Engineer (L3/L4) | 4 | about 3.5 hours | Coding x2 (different problems), system basics, behavioural |
| Senior (L5) | 5 | about 4.5 hours | Coding, system design, operations deep dive, behavioural, hiring manager |
| Staff (L6) | 5 to 6 | about 5 hours | Coding, system design, technical leadership (past project deep dive), behavioural, cross-team influence, hiring manager |
| EM (M1/M2) | 5 | about 4.5 hours | People management, delivery and execution, technical judgement (design review role-play), behavioural, hiring manager or peer EM |

Split anything over 3 hours across two days. Offer the candidate the choice.

## The signal map

Fill in a grid of competencies against rounds, marking P (primary) and S (secondary). Read it for three problems:

| Problem | How it shows | Fix |
|---|---|---|
| A competency with no P | Column of blanks or only S | Add it as primary to a round, or drop it from the scorecard |
| A round with three or more P | Too much to measure in one hour | Move one to another round |
| A competency only in one round | One interviewer's view decides it | Add a secondary elsewhere |

```mermaid
flowchart LR
    SC[Scorecard<br/>competencies + weights] --> SM[Signal map<br/>P and S per round]
    SM --> Q[Question bank<br/>versioned, with rubrics]
    Q --> R[Rounds]
    R --> F[Written feedback<br/>before debrief]
    F --> D[Debrief]
    D -->|calibration notes| Q
```

## Choosing round formats

| Format | Good for | Weak for | Notes |
|---|---|---|---|
| Live coding on a realistic task | Coding, debugging, communication | Design at scale | Use the candidate's own editor and tools; see [guide 06](06-interviewing-with-ai-tools.md) |
| Take-home | Code quality without time pressure | Fairness: favours people with free evenings | Cap at 2 hours, pay for longer, always discuss in a follow-up round |
| System design on a whiteboard | Trade-offs, quantification, failure handling | Coding | One problem, 60 minutes, with planned follow-ups |
| Past project deep dive | Scope, ownership, leadership (staff and above) | Anything the candidate has not done | Probe decisions and alternatives, not the architecture tour |
| Structured behavioural | Collaboration, conflict, mentoring | Technical depth | Same questions for every candidate, with follow-up probes |
| Role-play (EM) | Feedback conversations, prioritisation | Long-term people outcomes | Interviewer plays a report or a peer with a written brief |

Avoid trivia ("what does this flag do?"), puzzles unrelated to the job, and "culture fit" chats without questions. They correlate with confidence and familiarity, not with performance.

## Questions and the question bank

- Each question has an ID and version (SD-07 v3), the competencies it targets, planned follow-ups, and a rubric of what 1 to 4 look like (see [guide 03](03-rubrics-for-each-round.md)).
- Retire questions that leak online or that stop separating candidates (everyone scores 3).
- New questions are piloted on internal volunteers at the target level before real use.

## Timing and the candidate's week

| Stage | Target |
|---|---|
| Application to recruiter screen | 5 working days |
| Screen to onsite | 10 working days |
| Last round to feedback submitted | 24 hours |
| Last round to decision communicated | 3 working days |
| Offer to answer deadline | 5 to 7 working days, extendable |

A loop that takes six weeks loses most candidates with options. Measure time in each stage and look at where candidates withdraw.

## Candidate experience

Tell the candidate, in writing, before the loop:

- The rounds, their length and what each looks for.
- Which tools are allowed in each round (editor, documentation, AI assistants).
- That accommodations are available, and how to ask without justifying.
- When they will hear back.

Every candidate who reaches the onsite gets a decision on time and is offered brief feedback. People talk; a fair, fast, transparent process is a recruiting advantage, and a slow, opaque one shows up in reviews of the company.

## Interviewer pool

| Rule | Why |
|---|---|
| At least 5 trained interviewers per round type | Scheduling within 10 days needs depth |
| No interviewer does more than 3 interviews a week | Fatigue lowers note quality |
| Pools mix teams | Reduces "people like us" scoring |
| Calibration every quarter | See [guide 04](04-debriefs-and-calibration.md) |

## Checklist

- [ ] Signal map has a P for every competency and no round with more than two P.
- [ ] Questions come from a versioned bank with rubrics.
- [ ] Total time fits the level, split across days if over 3 hours.
- [ ] Tools allowed per round are stated to the candidate in advance.
- [ ] Stage times measured; decision within 3 working days of the last round.
- [ ] Interviewers trained, pools mixed, weekly load capped.

Next: [rubrics for each round](03-rubrics-for-each-round.md).
