<!--
Section index: scorecards, interview loops, rubrics, debriefs, bias and AI tools in hiring.
Author: Animesh Kumar Dubey
-->

# Hiring

Author: Animesh Kumar Dubey

How to hire engineers and engineering managers on evidence: scorecards written before the first interview, loops that measure every competency twice, rubrics that make scores comparable, debriefs that resist the loudest voice, controls against bias, and interviews designed for candidates who use AI assistants. Candidates and panels in the examples are fictional and identified by ID only.

## Guides

| # | Guide | What it gives you |
|---|---|---|
| 01 | [Scorecards by level](01-scorecards-by-level.md) | Outcomes first, a competency model for Engineer, Senior, Staff and EM, must-haves and the 1-4 scale |
| 02 | [Designing the interview loop](02-designing-the-interview-loop.md) | Loops by level, the signal map, round formats, timing targets and candidate experience |
| 03 | [Rubrics for each round](03-rubrics-for-each-round.md) | 1-4 rubrics for coding, system design, behavioural and leadership rounds, and how to write the score down |
| 04 | [Debriefs and calibration](04-debriefs-and-calibration.md) | A debrief flow, decision rules, down-levelling, and quarterly calibration with measures |
| 05 | [Reducing bias](05-reducing-bias.md) | The common biases, controls by stage, and how to measure whether they work |
| 06 | [Interviewing when candidates use AI tools](06-interviewing-with-ai-tools.md) | A tool policy per round, redesigned coding tasks, signals to look for, and integrity |

## Templates

| Template | Use it for |
|---|---|
| [scorecard](templates/scorecard.md) | The role's outcomes, competencies and coverage |
| [interview-loop](templates/interview-loop.md) | Rounds, signal map, logistics and candidate experience |
| [interview-feedback](templates/interview-feedback.md) | One interviewer's evidence and scores for one round |
| [debrief](templates/debrief.md) | The record of the decision meeting |

## Worked examples

| Example | Template |
|---|---|
| [Scorecard: Senior Backend Engineer, Ledger Core](examples/scorecard-senior-engineer-ledger.md) | scorecard |
| [Loop: Senior Backend Engineer](examples/interview-loop-senior-engineer.md) | interview-loop |
| [Feedback: staff system design round](examples/feedback-staff-system-design.md) | interview-feedback |
| [Debrief: C-0412](examples/debrief-c-0412.md) | debrief |

## The flow

```mermaid
flowchart LR
    S[Scorecard] --> L[Loop and signal map]
    L --> I[Interviews with rubrics]
    I --> F[Independent feedback]
    F --> D[Debrief]
    D --> O[Offer at a level]
    D -->|calibration notes| L
```
