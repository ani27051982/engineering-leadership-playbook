<!--
Guide: practical controls that reduce bias in engineering hiring, and how to measure whether they work.
Author: Animesh Kumar Dubey
-->

# Reducing bias in hiring

Author: Animesh Kumar Dubey

Everyone involved in hiring is biased; the question is whether the process lets those biases decide. Good intentions do little on their own. What works is structure: the same questions, rubrics written in advance, independent scoring, and measuring outcomes by group. This guide lists the controls by stage, the biases each one targets, and how to tell whether they are working.

## The biases that show up most

| Bias | How it shows in engineering interviews |
|---|---|
| Affinity ("like me") | Higher scores for candidates who share the interviewer's background, school, previous employer or hobbies |
| Halo and horns | One strong or weak moment colours every score |
| Confidence as competence | Fluent, assertive answers scored higher than correct, hesitant ones |
| Anchoring | The first opinion voiced in a debrief sets the range for everyone else |
| Familiarity with the format | Candidates who have practised a style of interview (whiteboard puzzles, a specific framework) look stronger than they are |
| Contrast | A candidate scored against the previous candidate instead of against the rubric |
| Accent and fluency | Non-native speakers scored lower on "communication" for reasons unrelated to the job |

## Controls by stage

```mermaid
flowchart LR
    A[Job description] --> B[Sourcing and screening]
    B --> C[Interviews]
    C --> D[Debrief]
    D --> E[Offer and level]
    A -.- a1[Outcomes not credentials<br/>Must-haves only]
    B -.- b1[Structured screen<br/>Broader sourcing]
    C -.- c1[Same questions<br/>Rubrics, notes on behaviour]
    D -.- d1[Independent feedback<br/>Scores before talk]
    E -.- e1[Level by scorecard<br/>Pay bands]
```

### Job description

- Describe outcomes and must-haves, not a wish list. Long lists of requirements discourage qualified people who read them literally.
- Remove proxies: specific degrees, "top-tier company", years of experience. Use them only if they are genuinely required and you can defend why.
- State the salary band, the interview process and the tools allowed.
- Run the text through a plain-language review; avoid in-group jargon.

### Sourcing and screening

- Source beyond referrals. Referral-heavy pipelines reproduce the current team.
- Screen against written criteria from the scorecard; two reviewers for borderline CVs.
- Hide names, photos and schools from CV screeners where your tooling allows.

### Interviews

- **Same questions, same rubric**, from the versioned bank ([guide 02](02-designing-the-interview-loop.md)).
- **Notes on behaviour**: what was said and done, not impressions.
- **Score "communication" on the job's needs**: can they explain a trade-off clearly enough for a colleague to act on it? Accent, pace and idiom are not the job.
- **Tell candidates the format in advance**, so familiarity with it is not what you measure.
- **Offer accommodations without justification**: extra time, written questions, breaks.
- **Diverse panels**: at least one interviewer from outside the hiring team, and mixed backgrounds where the pool allows. This is a control on affinity, not a token.

### Debrief

- Independent written feedback before the debrief ([guide 04](04-debriefs-and-calibration.md)).
- Scores on screen before anyone talks; junior interviewers speak first.
- The facilitator challenges adjectives ("not a culture fit", "low energy", "not technical enough") by asking for evidence.

Ban **"culture fit"** as a criterion. Replace it with the specific behaviours you value (gives and takes feedback in review, writes things down, asks for help) and score those.

### Offer and level

- Level is set against the scorecard ([guide 04](04-debriefs-and-calibration.md)); down-levelling decisions are reviewed by someone outside the panel.
- Pay is set from bands by level, not from the candidate's current salary or negotiating skill. Where the law allows asking for salary history, do not.

## Measuring whether it works

Track by stage and, where the law allows you to collect the data, by group. Ask for it as an optional self-report, keep it away from everyone who scores or decides, and have employment counsel check the form for each country you hire in:

| Stage | Measure | Signal |
|---|---|---|
| Applications | Share of applicants by group vs the available talent pool | Job description or sourcing problem |
| Screen pass rate | By group | Screening criteria or reviewers |
| Onsite pass rate per round | By group and by interviewer | A round or an interviewer with a large gap |
| Offer rate and level | By group | Debrief or levelling problem |
| Offer acceptance | By group | Offer, process or reputation problem |
| 12-month performance and retention of hires | By group | Whether the loop predicts the job equally well for everyone |

Small numbers are noisy: with 40 hires a year, a single quarter's gap means little. Look at rolling 12-month data and at the questions and interviewers with persistent gaps. When a round shows a gap, read its feedback forms for patterns in the language used before changing the question.

## What not to do

- **Do not lower the bar for some groups.** It harms the people hired and the trust in the process. Remove bias from the bar instead.
- **Do not rely on training alone.** A one-hour unconscious-bias session without process changes has little measurable effect on behaviour.
- **Do not hide gaps.** If a round has a gap, fix it openly; interviewers usually respond well to data about their own scoring.

## Checklist

- [ ] Job descriptions list outcomes and two or three must-haves, with the salary band.
- [ ] Every round uses bank questions with rubrics; the format is shared in advance.
- [ ] "Culture fit" replaced by named behaviours.
- [ ] Feedback independent and written before the debrief; facilitator challenges adjectives.
- [ ] Pay set from bands; no salary history.
- [ ] Pass rates by stage, round and interviewer reviewed quarterly.

Next: [interviewing when candidates use AI tools](06-interviewing-with-ai-tools.md).
