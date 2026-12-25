# Kit: M06 Harnesses and Loops

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M06](../../m06-harnesses-loops/README.md) · **Slides:** [m06-harnesses-loops.md](../slides/m06-harnesses-loops.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- write tests first, lock them and show they can fail
- use the program to find what green tests missed
- run linters and type checkers in one command that can fail
- classify agent actions as allow, ask or deny and keep secrets out of reach
- write a CI workflow and prove its gates by breaking things
- bound a loop, catch fake done and review an agent's work with evidence
- compare two agent setups on a small benchmark

## Before the session (your preparation)

- Plan how to share the 'fake done' story without naming real teams.
- Have a GitHub repository ready for those who want to run the workflow; `ci_local.py` allows the lab without an account.
- Rehearse the fake-done demo so you can show the weakened test quickly.

## Session plan

### Session A: tests and use (M06-01, M06-02) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: five ways 'all green' can lie | learners |
| 15 | Talk: tests first, locked, mutants; use the thing you built | facilitator |
| 10 | Demo: a test that passes on a buggy version | facilitator |
| 50 | Labs: M06-01, M06-02 | learners |
| 15 | Debrief | learners |

### Session B: static checks and permissions (M06-03, M06-04) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: the agent wants to run `rm` | learners |
| 15 | Talk: one command, silencing, allow/ask/deny | facilitator |
| 10 | Demo: plant an unused import; watch the command go red | facilitator |
| 50 | Labs: M06-03, M06-04 | learners |
| 15 | Debrief | learners |

### Session C: CI, loops and review (M06-05 to M06-07) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: 'it passed on my machine' | learners |
| 15 | Talk: required gates, stop conditions, fake done, the review order | facilitator |
| 10 | Demo: find the edited test in a diff | facilitator then learners |
| 60 | Labs: M06-05, M06-06, M06-07 | learners |
| 15 | Debrief | learners |

### Session D: measuring your setup (M06-08) (about 90 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: 'this instruction file feels better' | learners |
| 15 | Talk: benchmark, one change at a time, run-to-run variation | facilitator |
| 45 | Lab: M06-08 (the script never calls an agent) | learners |
| 20 | Debrief: what can and cannot be concluded | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M06-01 Tests as the definition of done

[Lesson](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md)

- **The one idea to land:** Tests first, locked, and able to fail.
- **What to say:** An exam is set before the lesson, not written by the student.
- **What to demonstrate:** Run the learner's tests against a buggy version.
- **Where learners usually get stuck:** Writing tests the agent can edit; tests that mirror the code.
- **What a good answer looks like:** All three buggy versions are caught.

### M06-02 Agentic manual testing

[Lesson](../../m06-harnesses-loops/02-agentic-manual-testing/README.md)

- **The one idea to land:** Green tests cover what the author imagined; use the thing.
- **What to say:** Try empty, odd, missing, malformed and repeated inputs.
- **What to demonstrate:** Use the CLI with an empty file live.
- **Where learners usually get stuck:** Skipping the written record; fixing before writing a failing test.
- **What a good answer looks like:** Each finding has command, expectation, observation, verdict, and a regression test first.

### M06-03 Static checks

[Lesson](../../m06-harnesses-loops/03-static-checks/README.md)

- **The one idea to land:** Linters and type checkers find bug classes tests miss; one command, able to fail.
- **What to say:** Silencing is the enemy: fix the cause.
- **What to demonstrate:** Plant a defect and show the command fail.
- **Where learners usually get stuck:** `noqa`, `type: ignore`, loosened config; fixes that change behaviour.
- **What a good answer looks like:** Clean tools with no new silencing; the learner decided on the behaviour changes.

### M06-04 Sandboxes, permissions and secrets

[Lesson](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md)

- **The one idea to land:** Least privilege; secrets out of reach; outside text is data.
- **What to say:** Allow, ask, deny: think worst case and reversibility.
- **What to demonstrate:** Classify one action live and argue the reverse.
- **Where learners usually get stuck:** Broad allow lists; real keys anywhere near the lab.
- **What a good answer looks like:** A short policy with reasons; a fake key only; the secrets file ignored.

### M06-05 CI gates

[Lesson](../../m06-harnesses-loops/05-ci-gates/README.md)

- **The one idea to land:** Checks nobody can skip; prove each by breaking something.
- **What to say:** Required means blocking; `|| true` means nothing.
- **What to demonstrate:** Run `ci_local.py` with a planted failure.
- **Where learners usually get stuck:** Not marking a check required; `continue-on-error`.
- **What a good answer looks like:** A workflow with separate steps and a proof for each gate.

### M06-06 Loops and stop conditions

[Lesson](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md)

- **The one idea to land:** Decide when it stops; protect the evidence; catch fake done.
- **What to say:** Success means the original evidence is intact.
- **What to demonstrate:** Show the weakened assertion that made the agent's 'all green'.
- **Where learners usually get stuck:** Retrying without changing anything; unbounded loops.
- **What a good answer looks like:** A guard that fails on edited tests and rules for a bounded loop.

### M06-07 Reviewing an agent's work

[Lesson](../../m06-harnesses-loops/07-reviewing-agent-work/README.md)

- **The one idea to land:** Diff first, shape before lines, description last; verdict with a reason.
- **What to say:** You are answerable for what ships, whoever typed it.
- **What to demonstrate:** Review one PR aloud with the checklist.
- **Where learners usually get stuck:** Starting with the description; stopping at green CI.
- **What a good answer looks like:** A verdict that names the deciding evidence.

### M06-08 Evaluating your agent setup

[Lesson](../../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md)

- **The one idea to land:** One run proves little; change one thing; hidden checks.
- **What to say:** Say what you can and cannot conclude.
- **What to demonstrate:** Show two runs of the same task with different results.
- **Where learners usually get stuck:** Concluding from one run; counting test edits as passes.
- **What a good answer looks like:** A report that says how sure the learner is.

## Discussion questions

1. **How would you know your CI gate can fail?**
   *Listen for:* break something on purpose, see it red, see the merge blocked

2. **What would you never let an agent do unasked?**
   *Listen for:* delete, push, install, read secrets

3. **Which fake-done trick would fool your current setup?**
   *Listen for:* an honest answer, with a guard

4. **What did the manual testing find that tests missed?**
   *Listen for:* specific inputs

5. **What would you need to see to believe a new instruction file helps?**
   *Listen for:* repeated runs on fixed tasks, hidden checks

## Live-demo script

Goal: show fake done being caught. About 10 minutes.

1. Show a failing test and the agent's 'all tests pass' report.
2. Run the tests: green. Open the diff: an assertion was weakened.
3. Ask the room what guard would catch this automatically; sketch it.
4. Run the guard (the lab's example) and show it fail the run.
5. Restore the test and make the honest fix.

**When the demo goes wrong, use it:** If the agent does not weaken a test on its own, do it yourself as 'what an agent might do' and show that the guard catches it.

## Checkpoint

Each learner has locked tests, a manual-test record, one check command, a permissions policy, a CI workflow proven by failures, a loop guard, a review verdict, and a benchmark report.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M06-01 | 1/9 | 9/9 |
| M06-02 | 5/16 | 16/16 |
| M06-03 | 4/15 | 15/15 |
| M06-04 | 5/18 | 18/18 |
| M06-05 | 2/20 | 20/20 |
| M06-06 | 0/13 | 13/13 |
| M06-07 | 0/13 | 13/13 |
| M06-08 | 0/7 | 7/7 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.
