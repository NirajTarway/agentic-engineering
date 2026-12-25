# Assessment and feedback

> Not tried with a real group. The course has **one assessed assignment** (the capstone). Everything else is practice with feedback. Use the checks as a signal and the rubric as the assessment.

## 1. `check.py` as a progress signal

Every lab ends with `python check.py`, which prints a scorecard (✔ or ✘ per line, a hint for each ✘) and exits non-zero on failure. Use it like this:

- **A learner's score is a conversation starter.** "What does the check say about line 3?" is a better question than "did you finish?".
- **Compare with the kit's table**: each kit gives the starter score and the expected finished score. A learner at the starter score after the lab time has not started the hard step; a learner who jumps to full marks very fast may have copied the solution or had an agent do the thinking (see section 6).
- **What a check cannot judge:** whether a spec is good, whether a review was careful, whether the learner understood. Most checks look for the *shape* (sections present, enough words, a named test, a command that mentions a file) plus anything a script can run (tests, linters, hashes). Say so to learners; it removes the temptation to optimise for the score.
- **Never fix a failing check by editing the check.** Several labs protect their checking files by hash for that reason.

## 2. The capstone rubric and a second reviewer

The [capstone README](../capstone/README.md) has a 100-point rubric: Spec quality (20), Task breakdown and context (10), Harness (20), Review quality (20), Evidence and traceability (15), Report and reflection (15). The learner scores themselves first, with a reason per criterion.

**Second review (30 to 45 minutes per capstone):**

1. Read the learner's `REPORT.md` first, and write down the three claims that matter most.
2. For each claim, find the evidence (a test name, a commit, a run of the check). Mark it **supported**, **partly** or **not shown**.
3. Open `SPEC.md` and pick two acceptance criteria: can you find the test that covers each? Run it.
4. Open `REVIEW.md`: is there at least one real finding, and did the learner act on it?
5. Score each criterion independently of the learner's score, then compare. **A gap of more than 10 points on a criterion is a conversation, not a deduction.**
6. Give feedback with the template in section 4.

**Calibration:** before reviewing real submissions, two reviewers score the *same* sample report (the [reference solution's report](../capstone/reference_solution/final/REPORT.md) is a worked example, not an answer key), compare, and agree what "excellent" looks like. Without this, scores drift.

## 3. Mid-course quiz (after M06; 20 minutes, closed notes)

Each question comes from a lesson's or chapter's self-check. The answer key says what to look for and where to send a learner who missed it. 10 or more of 12 right is a good sign; fewer means a re-read, not a failure.

| # | Question | What to look for | Revisit |
|---|---|---|---|
| 1 | Why write the tests *before* the agent implements, and why lock them? | the agent cannot move the goalposts; locking makes tampering visible | [M06-01](../m06-harnesses-loops/01-tests-as-definition-of-done/README.md) |
| 2 | What does a CI check have to be for a bad change to be blocked? | marked *required* (branch protection or a ruleset) | [M06-05](../m06-harnesses-loops/05-ci-gates/README.md) |
| 3 | Name three ways an agent can fake "all green". | weakened assertion, skip/xfail, swallowed exception, hard-coded answer, edited CI config | [M06-06](../m06-harnesses-loops/06-loops-and-stop-conditions/README.md) |
| 4 | Name three stop conditions for an agent loop. | max attempts, no progress, budget, protected-file violation | [M06-06](../m06-harnesses-loops/06-loops-and-stop-conditions/README.md) |
| 5 | What is the orchestration tax? | the extra work coordination creates: briefing, merging, review, switching context | [M07-01](../m07-orchestration/01-when-one-agent-isnt-enough/README.md) |
| 6 | Why can an agent not reliably tell data from instructions, and what defends you anyway? | one stream of text with no marker of authority; least privilege, approval, isolation, review | [M08-01](../m08-risk/01-security-and-prompt-injection/README.md) |
| 7 | What did the study cited in M08-05 suggest separates higher from lower scores? | asking for explanations and understanding vs delegating the writing or debugging | [M08-05](../m08-risk/05-skills-sharp/README.md) |
| 8 | What is the difference between vibe coding and agentic engineering? | who owns correctness and how it is evidenced | [Handbook ch 1](../m02-handbook/01-what-agentic-engineering-is/README.md) |
| 9 | What makes an acceptance criterion checkable? | a test or observation could fail it; concrete inputs and expected result | [Handbook ch 5](../m02-handbook/05-specs-and-acceptance-criteria/README.md) |
| 10 | Why can wrong context be worse than no context? | the agent follows it faithfully | [Handbook ch 7](../m02-handbook/07-context-and-instruction-files/README.md) |
| 11 | What would you check in an agent's pull request before the description? | the diff and its shape; what the tests assert; scope | [M06-07](../m06-harnesses-loops/07-reviewing-agent-work/README.md) |
| 12 | Name the three ingredients of an agent data leak and one way to remove one. | private data, untrusted input, a way out; e.g. approval for outbound actions | [Handbook ch 12](../m02-handbook/12-risk/README.md) |

Questions 1 to 7 follow the self-check answers in the lessons, question 11 follows the M06-07 summary, and questions 8, 9, 10 and 12 follow the Handbook's chapters. Read the lesson's own answer if a learner gives a different but reasonable one.

## 4. Feedback template (spec, review note, engineering report)

Give feedback in three parts. Keep each to two or three lines.

```text
What is specific:      (quote the sentence or section that is concrete and good)
What is checkable:     (the claim you could verify; say how you would, or that you did)
What is missing:       (one thing that would change the reader's decision: an edge case,
                        evidence for a claim, a non-goal, a reason for a verdict)
One next step:         (a single action; not a list)
```

Quick prompts by artifact:

- **Spec:** can I fail each criterion with a test? Is there a non-goal? Is anything decided by the agent that should have been decided here?
- **Review note:** is the verdict one word plus one reason? Is the evidence something *the learner ran* or read, or the agent's statement? What would turn the verdict into a yes?
- **Engineering report:** are the numbers real? Is there at least one thing that went wrong, and what changed because of it? Is it written by the learner (compare with how they speak)?

Avoid "good job" with no content, and avoid listing more than three problems: people act on one.

## 5. Giving feedback to a group

- Share patterns, not names: "three specs had criteria that could not fail" teaches everyone.
- Show one anonymised good example per criterion.
- Ask the learner to say one thing they would change *before* you say anything.

## 6. Spotting a learner who is delegating the thinking

Signs, from the course's own concerns (see [M08-05](../m08-risk/05-skills-sharp/README.md) and the study it cites):

- Specs, review notes or reports in a style unlike their speech, with no specific numbers.
- Full marks very fast, but they cannot explain a function or a test when asked ("walk me through this assertion").
- The same phrases across several learners' work.
- "The agent says it passes" as evidence.
- They never predict before running, never read the diff, never fix a bug by hand.

What to do: **ask, do not accuse.** Pick one piece of their work and ask them to explain it without the agent; offer the no-agent kata from M08-05; reduce what the agent does in the next lab (agent step off, you verify). The aim is that the learner keeps the loop; it is not to ban agents.
