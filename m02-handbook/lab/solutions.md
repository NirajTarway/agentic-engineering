# Solutions: the concept-to-practice map

There is no single right map: yours depends on your project. This one is a **reference for a different project** (Tally, a small expense tool used by a team), to show the level of specificity to aim for. Do not copy it; check that your answers are as concrete.

Tested: this text passes `python check.py` 8/8; the empty lab shows 0/8.

## Reference `CONCEPT_MAP.md`

````markdown
# Concept map

## My project
Tally is a small expense-splitting tool used by a team of eight to share trip costs. It started as a script, now holds real money for finance each month, and will live for years, so most changes need care.

## Chapter 1: What agentic engineering is

**Where it applies:** Our team's billing helper is a one-person script today but will be used by finance every month, so it is no longer a throwaway. Renaming a folder of files is still vibe-coding material.
**What I would do:** Use quick vibe coding for the folder-rename script and the engineered way for anything that touches money. Write that rule in the README so a newcomer sees the line.
**Evidence I would want:** The README rule itself, and a pull request label `engineered` or `quick` on each change, checked in the review.

## Chapter 2: The agentic SDLC and who owns what

**Where it applies:** Every change to the settle-up logic goes through the seven phases; today the context and verification phases are the ones with no artifact at all.
**What I would do:** Add a short `docs/` note per change: spec link, the files given to the agent, the test output and the verdict. Start with context and verification.
**Evidence I would want:** A `docs/changes/` folder with one file per merged change; the check is that the folder has a file for each pull request.

## Chapter 3: How a coding agent works, and its limits

**Where it applies:** The agent will touch the rounding code, where invented APIs and silent scope creep would be most costly, and our long sessions will bury the original request.
**What I would do:** Keep sessions short with a hand-off note, give it the real library version, and make it paste the failing output rather than describe it.
**Evidence I would want:** The pasted `pytest -q` output in each pull request and a diff that touches only the files named on the task card.

## Chapter 4: The engineer's job

**Where it applies:** The reviewer of each agent-written pull request is a named person, not the author of the prompt, and they give the ship or block verdict.
**What I would do:** Review the diff before the description, read what the tests assert, and write the verdict and the deciding reason as the first comment.
**Evidence I would want:** A review comment starting with `Verdict: ship` or `Verdict: block` plus a reason, and the test run output the reviewer reproduced.

## Chapter 5: Specs and acceptance criteria

**Where it applies:** The next change is a rule for splitting an amount that does not divide evenly; today it lives in a chat message and nowhere else.
**What I would do:** Write a one-page spec with the tie-breaking rule and three Given/When/Then criteria, and turn two of them into failing tests myself first.
**Evidence I would want:** The `SPEC.md` file and the two tests, seen failing in the first `pytest` run before any implementation exists.

## Chapter 6: Task decomposition and planning

**Where it applies:** Adding multi-currency support is too large for one prompt; it touches storage, totals and the command line.
**What I would do:** Cut it into five vertical task cards, each ending in one commit, and ask for a plan before every card, checking each claim that something is unused.
**Evidence I would want:** The `PLAN.md` file with corrections written in, and one commit per card whose files match the card's list.

## Chapter 7: Context engineering and instruction files

**Where it applies:** The agent keeps using the wrong test command and style; a newcomer has the same problem, so the repository needs one briefing for both.
**What I would do:** Write a short `AGENTS.md` with the test and lint commands, the layout and two hard limits; leave out the long architecture document and point to it.
**Evidence I would want:** Run the same task with and without `AGENTS.md` in fresh sessions and compare the test command and style used in each result.

## Chapter 8: Reusable know-how

**Where it applies:** The same review request is typed differently every time and the results vary in depth.
**What I would do:** Save one reviewed prompt in `prompts/review.md` and two small passing examples in `EXAMPLES/`, then point the agent to them instead of pasting.
**Evidence I would want:** The files exist, the examples run under `pytest`, and the review prompt was tried on two old pull requests with notes on what it found.

## Chapter 9: Harnesses

**Where it applies:** We have unit tests only; no manual test of the command line, no static checks in one command, and CI is advisory rather than required.
**What I would do:** Write the tests first and lock them, add ruff and mypy behind one `make check` command, then make the CI job required and plant a defect to watch it fail.
**Evidence I would want:** A red CI run from a deliberately planted unused import, a branch rule that blocks the merge, and the `check` command exiting non-zero.

## Chapter 10: Loops, review and evaluation

**Where it applies:** An overnight loop that retries failing tests could weaken them; reviews today stop at a green build.
**What I would do:** Set five attempts, stop on no progress, guard against edits to `tests/`, and review the diff with a checklist ending in a written verdict.
**Evidence I would want:** A CI step that fails if the number of tests drops or `skip` appears in the diff, and a loop log showing why it stopped.

## Chapter 11: Orchestration and automation

**Where it applies:** Two chores are independent (the export and the docs) and large enough to try in parallel; the release must not run without a person.
**What I would do:** Use one worktree per agent, merge and run integration tests, and add an approval checkpoint before the tag with the evidence shown.
**Evidence I would want:** Two branches touching different files, the integration test run after merge, and a release log with the approver's name and time.

## Chapter 12: Risk

**Where it applies:** The agent would read issue text from outsiders and can open pull requests, which makes private code plus untrusted input plus a way out.
**What I would do:** Close the way out by requiring approval for outbound actions, keep secrets out of reach, vet any new dependency, and write a one-page policy listing what is never delegated.
**Evidence I would want:** The policy file with an owner and a review date, a commit hook that rejects messages without a spec reference, and the dependency check output.

````

## What makes these answers good

- **Where it applies** names a place in the project ("the rounding code", "the release", "issue text from outsiders"), not a topic.
- **What I would do** is an action you could start tomorrow ("write a one-page spec with the tie-breaking rule"), not a principle ("write good specs").
- **Evidence I would want** is something you could open, run or read ("a red CI run from a planted unused import"); if you could not check it, it is not evidence.

## Common weak answers

- "Use agents responsibly" (no place, no action, no evidence).
- Evidence that is only the agent's statement ("the agent says it passes").
- Every chapter answered with "write tests" (chapters 5, 9 and 10 are different things).
