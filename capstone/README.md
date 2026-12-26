# Capstone: ship a feature, agentic-style

**The brief.** Take one feature from idea to merged, tested, reviewed code with an agent, and write up the evidence. You use everything from the course: a spec with acceptance criteria, a task breakdown and instruction file, a harness (tests first, CI, permissions), implementation with the agent one task at a time, a real review, and an honest engineering report.

**You own every artifact.** The agent implements; you decide, review and sign off. This is the one assignment in the course that is *assessed*, with a rubric, but the assessor is you (and, if you wish, a peer).

| | |
|---|---|
| **Time** | about 6 to 10 hours, spread over several sittings |
| **Prerequisites** | M03 to M09 (M10 helps if you also want to deploy the feature) |
| **Tools** | Python 3.11+, git, an agent tool, optionally a GitHub repository for a real pull request |

## Choose your project

- **(a) A Tally feature** from the five in [`starter/FEATURES.md`](starter/FEATURES.md): recurring expenses, receipts, budgets, multi-group, or CSV import. A complete worked example of **CSV import** is in [`reference_solution/`](reference_solution/README.md): look at it **after** you have written your own spec, not before.
- **(b) A feature in your own project**, if it has tests (or you add them first). Copy the artifacts, the CI workflow and `check.py` from `starter/`, and adjust the protected-test list in `check.py` to your own existing tests.

## Setup (option a)

```bash
cp -r starter my-capstone   # or copy the folder in your file manager
cd my-capstone
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main
git add -A
git commit -m "Baseline: Tally at the course snapshot"
python check.py
```

**What you should see:** `check.py` ends with `7/21 checks passed` (the baseline passes the protected-test, pytest, CI, dependency, clean-tree and key checks; everything else is yours to build).

## Milestones (each with a "done when"; commit at each; name the task in every commit message)

1. **Spec and acceptance criteria.** Copy `SPEC.template.md` to `SPEC.md`. *Done when:* a stranger could build what you mean from it; every acceptance criterion `AC1`... can be checked by a test or a command; there are non-goals and open questions; you have read it against this checklist: *testable? ambiguous words? what is out of scope? who decides the open questions?*
2. **Task breakdown and instruction file.** `TASKS.md` (copy the template; tasks `T1`..., each with a **Done when**) and `AGENTS.md` (commands, conventions, boundaries that protect the starter's tests). *Done when:* each task is small enough to finish, test and commit on its own.
3. **Harness.** Tests first (new test files, each naming the acceptance criteria it covers, such as `test_ac3_...`), static checks of your choice, the CI workflow from the starter (read-only permissions, a timeout, no secrets), and the permission settings for your agent (M06-04, M08-01). *Done when:* your tests fail for the right reason before any implementation.
4. **Implementation with the agent**, one task per commit, with **your review note per task** in `REVIEW.md`. *Done when:* each task's tests pass and you have read the whole diff.
5. **Final review and pull request.** Complete the *Final review* in `REVIEW.md` (six items you really checked) and write `PULL_REQUEST.md` (copy the template). If you use GitHub, open a real pull request with that text and let CI run. *Done when:* the suite and the CI command pass and you can explain the change without the agent.
6. **Engineering report.** `REPORT.md` from `report_template.md`: what you delegated and what you did yourself, the evidence it works, what went wrong, the cost (time and the agent usage your tool reports, or attempts and sessions), what you would do differently, and your self-assessment. *Done when:* a reader who was not there could judge your work from it.

Then run `python check.py`; it should end with `21/21 checks passed`.

## The rubric (100 points)

Score yourself honestly, give a reason for each, and (optionally) have a peer score you too.

| Criterion | Points | Excellent | Good | Needs work |
|---|---|---|---|---|
| **Spec quality** | 20 | Every criterion testable; real non-goals; open questions with owners; edge cases and failure behaviour specified (17 to 20) | Mostly testable; some vague wording or missing failure cases (11 to 16) | Criteria that cannot be checked, or restate the code (0 to 10) |
| **Task breakdown and context** | 10 | Small tasks with done-when lines; AGENTS.md protects tests and states real commands and boundaries (9 to 10) | Reasonable tasks, thin instructions (6 to 8) | Big tasks, no real instructions (0 to 5) |
| **Harness** | 20 | Tests first and failing for the right reason; protected tests; CI with narrow permissions; static checks; permissions set for the agent (17 to 20) | Tests and CI, but written after the code or without the safety settings (11 to 16) | Few or weak tests, no CI (0 to 10) |
| **Review quality** | 20 | Every diff read and run; real defects found and recorded; the six final items each backed by an action (17 to 20) | Diffs read, few findings, thin checklist (11 to 16) | Rubber-stamped, or the agent reviewed itself (0 to 10) |
| **Evidence and traceability** | 15 | Every criterion mapped to named tests and results; every commit names a task; CI result recorded (13 to 15) | Most criteria covered, some links missing (8 to 12) | Claims without evidence (0 to 7) |
| **Report and reflection** | 15 | Specific, honest, with real numbers and at least two real problems; concrete changes for next time (13 to 15) | Accurate but general (8 to 12) | Boastful, vague, or written by the agent (0 to 7) |

## How to submit

Your submission is the repository: `SPEC.md`, `TASKS.md`, `AGENTS.md`, `REVIEW.md`, `PULL_REQUEST.md`, `REPORT.md`, the code and tests, and the commit history. Optional: open a pull request (on your own fork or between learners) so that someone else can review it against the rubric.

## What `check.py` can and cannot do

It verifies that the artifacts exist with their required sections and lengths, that the starter's tests are unchanged, that your tests pass and mention every acceptance criterion by name, that the CI workflow is safe, that every commit names a task, that tests came before the code, and that no key-like strings are committed. **It cannot judge quality**: whether your spec is good, your review careful or your report honest is for you and your reviewer, using the rubric. A green check is the minimum, not the grade.

## Honest notes

- The reference solution's review and report are **illustrative worked examples** composed for teaching: their events and their time figures are not measurements of a real session. Yours must describe what really happened.
- Tool-specific details (your agent's permission settings, CI action versions) change quickly; look up the current documentation (not checked here).

## Navigation

Previous: [M10-05 Maintenance with agents](../m10-operations/05-maintenance-with-agents/README.md) · Course home: [README](../README.md)
