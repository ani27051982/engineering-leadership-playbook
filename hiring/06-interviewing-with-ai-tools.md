<!--
Guide: designing interviews for a world where candidates use AI coding assistants.
Author: Animesh Kumar Dubey
-->

# Interviewing when candidates use AI tools

Author: Animesh Kumar Dubey

Engineers use AI assistants every day: to draft code, write tests, explain unfamiliar APIs and summarise logs. An interview that bans them measures a way of working the candidate will not use in the job; an interview that ignores them measures how good the assistant is. The useful question is not "did they use AI?" but "can they produce correct, maintainable work and explain it, with the tools they will actually have?" This guide covers policy, round design, what to look for, and integrity.

## Pick a policy per round, and say it in advance

| Round | Recommended policy | Why |
|---|---|---|
| Coding | Allowed, with the candidate's own tools, screen shared, and the candidate says what they use | Matches the job; you see how they direct, check and correct the tool |
| System design | Allowed for lookups (a library's limits, a protocol detail), not for generating the design | The design reasoning is what you measure |
| Behavioural and leadership | Not relevant; conversational | The evidence is the candidate's own experience |
| Take-home | Allowed, and asked about in the follow-up | Unenforceable to ban; the follow-up discussion carries the signal |
| Screening quizzes and online tests | Avoid | Answerable by any assistant; they measure nothing useful now |

State the policy in the invitation and repeat it at the start of each round. Candidates who are told nothing make different assumptions, and you end up measuring their guess about the rules. Ambiguity also creates integrity problems that are not the candidate's fault.

## Redesign the coding round

Tasks that an assistant solves in one prompt (implement a well-known algorithm, a classic puzzle) no longer separate candidates. Tasks that do:

| Task type | Example | What it reveals |
|---|---|---|
| Extend an existing codebase | Add multi-currency support to a 400-line posting library with existing tests and conventions | Reading code, fitting style, not breaking invariants |
| Find and fix a subtle bug | A rounding error that appears only for some currencies, with a failing customer report | Debugging, hypothesis testing, checking the assistant's suggestions |
| Review generated code | Twenty lines of plausible generated code with a concurrency bug and an idempotency gap | Judgement; this is now a daily task |
| Change under constraints | "Make this idempotent without changing the public API" | Design reasoning inside real limits |

Keep the domain small and explain it up front, so you measure engineering, not domain knowledge. A one-page domain guide sent in advance helps everyone equally.

## What to look for

| Signal | Strong | Weak |
|---|---|---|
| Directing the tool | Breaks the problem down; gives the assistant precise context; asks for small pieces | Pastes the whole task and accepts the output |
| Verifying output | Reads generated code line by line; runs and writes tests; spots wrong assumptions | Trusts output that compiles |
| Correcting | Notices when the suggestion is wrong and says why | Iterates prompts blindly until tests pass |
| Explaining | Can explain every line they submit and the alternatives | Cannot explain code they submitted |
| Knowing when not to use it | Writes the tricky invariant themselves; uses the tool for boilerplate | Uses it for everything, including what they do not understand |

Add a rubric row to the coding round for "verification and judgement with tools", scored like any other dimension (see [guide 03](03-rubrics-for-each-round.md)).

### Probes that work

- "Walk me through this function the assistant wrote. What happens if this call times out?"
- "What would you check before merging this?"
- "The tests pass. What are they not testing?"
- "Do this next part without the assistant, and talk me through it." (Use sparingly and say in advance that it may happen.)

## The system design round

Assistants change system design interviews less than coding ones, because the round is a conversation about trade-offs. Two adjustments help:

- Ask for **numbers the candidate computes**: requests per second at peak, storage per year, cost per month. Reasoning aloud about estimates is hard to fake.
- Use **follow-ups about failure**: a dependency that times out after accepting a request, a 10x spike, a migration. The [payment system](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/payment-system) and [rate limiting](https://github.com/ani27051982/engineering-tutorials/tree/main/system-design/rate-limiting) lessons in engineering-tutorials are good sources of failure scenarios.

## Integrity

When tools are allowed openly, most integrity problems disappear. The ones that remain:

| Concern | Response |
|---|---|
| Undisclosed tool use where it is not allowed | The policy was stated; ask the candidate directly and neutrally; decide on the evidence of the whole loop, not on suspicion |
| Someone else taking the interview | Identity check at the start of each video round, as for any interview |
| Answers read from a second screen in behavioural rounds | Specific follow-up probes ("what did your manager say next?") reveal rehearsed answers whatever their source |
| Take-home done by someone else | The follow-up round asks the candidate to extend their own submission live |

Do not use "AI detectors" on code or written answers. They are unreliable, and acting on a false positive is unfair to the candidate.

## Interviewer preparation

- Interviewers practise the task with the same assistants candidates are likely to use, so they know what a one-prompt answer looks like and where the tools tend to go wrong on it.
- Feedback forms record which tools the candidate actually used, not only which were allowed (a calibration note from the [C-0412 debrief](examples/debrief-c-0412.md)).
- Calibration sessions include at least one written-up session where the candidate used an assistant. Use a recording only if the candidate agreed to it in advance and in writing.

## Checklist

- [ ] Tool policy decided per round and sent to the candidate in advance.
- [ ] Coding tasks extend, debug or review real code rather than reproduce known algorithms.
- [ ] Rubric includes verification and judgement with tools.
- [ ] Probes ask the candidate to explain and test generated code.
- [ ] Feedback records the tools actually used.
- [ ] No AI-detector tools used to judge candidates.
