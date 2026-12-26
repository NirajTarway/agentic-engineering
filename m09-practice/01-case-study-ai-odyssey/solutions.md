# Solutions: M09-01

Your mapping will differ; what matters is that every claim is backed by a quote or marked 'not shown'.

## Reference `CASE_STUDY.md`
````markdown
# Case study: how one AI Odyssey lesson was built

## The lesson I traced

Commit: f699bb6, "Add lesson M05-01: an EDA checklist and workflow" (2026-12-23).

## From request to commit, by phase

### Plan

Practice: spec-first
Evidence: not shown
Reading: the commit history contains no planning document; I would expect a plan with a numbered lesson list and status, which the public repository may keep in README files rather than commit messages.

### Specify

Practice: spec-first
Evidence: "Exercises: the checklist's first steps on the penguins, redundant columns, the zero-fare passengers, port vs class"
Reading: the commit message lists the exercises and what each one covers, which reads like a checklist of requirements the lesson was built to meet, written in plain words.

### Design

Practice: context engineering
Evidence: "a nine-step EDA checklist (context, shape and types, duplicates and redundancy, missing values, distributions, target, relationships, anomalies, questions)"
Reading: the lesson has a fixed structure with named steps, and a fixed structure is what lets an agent be briefed with the same shape for every lesson in the module.

### Build

Practice: orchestration
Evidence: "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
Reading: the trailer marks the commit as agent-assisted, so a person can see which work involved an agent, while the human author is still the accountable owner of the commit.

### Test

Practice: harness
Evidence: "all four notebooks executed with no errors in the local venv and the Colab-pinned venv"
Reading: the message reports tests run in two environments, which is a harness that checks the lesson where learners will really run it, not only where it was written.

### Review

Practice: checkpoint
Evidence: not shown
Reading: a human review step is not visible in commit messages; I would expect an "awaiting review" status in the repository's README files and a later commit marking the lesson as reviewed.

### Release

Practice: checkpoint
Evidence: "Add lesson M05-01: an EDA checklist and workflow"
Reading: one commit per lesson, with a fixed subject pattern, makes each lesson a unit that can be reviewed, reverted or released on its own after the checks pass.

### Maintain

Practice: harness
Evidence: "do not render in Google Colab"
Reading: later fixes show that problems still appeared after release, so the harness is never complete; each fix is a chance to add a check that would have caught it.

## Problems found after the fact

1. Commit 5d10aac, "Fix missing graphs in Colab: draw widget charts with Matplotlib". Its message says "Plotly figures shown inside ipywidgets callbacks (interact, Output, buttons) do not render in Google Colab." The charts worked where they were written but not where learners run them, so a test run in the Colab-pinned environment (harness) would have caught it before release.
2. Commit 220d348, "M01-18: check the next_day loop against NumPy's matrix_power". The subject shows a loop was verified against an independent implementation after the fact; checking each loop's result against a known-good method before publishing (a loop with an independent check) would have caught any error sooner.

## Two improvements to the harness

1. Add a documented, automated check that runs every notebook in the Colab-pinned environment on each lesson commit and records the result, strengthening the harness so that environment problems like the missing graphs fail before release. I would know it worked if no later commit were needed to fix a Colab-only failure.
2. Record the review step in the history: a commit or tag when a person marks a lesson as reviewed, with the reviewer's checklist, strengthening the checkpoint practice so that "reviewed" is visible and auditable, not only a status word in a README.

## What the repository does not show

The public history does not show the prompts given to the agent, the time spent, how many attempts a lesson needed, what the reviewer actually looked at, or which problems the harness caught before they were committed. I therefore cannot say how much of each lesson the agent wrote, or how large the cost was.
````

## Exercise 1
Commit 21fe6dd (the full EDA case study) names the data checks (stray files, wrong metadata, flagged hours), so Design and Test are easy to evidence; 568860a (encoding) quotes measured numbers (R² values) that show the harness comparing approaches on data. Release and Review stay thin in all three.

## Exercise 2
The commits mention: local and Colab-pinned environments; online and offline runs; widget callbacks and negative tests; quoted numbers checked against outputs; links checked. A solo project most easily skips the second environment and the offline run, because they take time and everything works on the author's machine. The cost appears later, as the Colab fix commit shows.

## Exercise 3
Plan and Specify: a plan file and an issue per lesson. Review: a pull-request review or a "reviewed" commit with a checklist. Session record: a summary stored with the commit (M08-06). Small habits: link every commit to a spec line; record the reviewer's name and date in the status table.

## Exercise 4
Typically a personal repository shows Build and Release (commits), some Test (CI) and little of Plan, Specify, Review. That is the signal to add a spec reference and a review record.

## Exercise 5
One project, chosen by its author (selection bias); no comparison without agent practices (no control); success measured by the author. To answer: more projects, written criteria set in advance, independent reviewers, and measures such as defects found after release.

## The last lab step: one day of work
A person noticed events 1 and 5. A deliberate test with wrong solutions noticed 2 and 3. A tool reported event 4, wrongly. Running the code and comparing noticed 6.

- *Event 1:* refuse a commit with a new lesson when the prompt file has no entry for it. It would still miss a prompt that was written afterwards, or a bad one.
- *Event 5:* search the linked pages for "Coming soon", or keep a list of unfinished lessons and compare. It would still miss a finished page that teaches something else.
- *Event 4:* for changing the code: it was quick, and the new version reads just as well. For changing the checker: the next person with such code gets the same false alarm, and people learn to ignore a tool that is often wrong. Here the alarm came back within hours. A good answer names the price of the side you chose.

## Exercise 6
Look for the last column. "I was more careful" is not a change; a rule, a check, a smaller task or a better instruction file is.

## Self-check
1. Traceability: it marks agent-assisted work so it can be reviewed and audited (M08-06).
2. Learners run the lesson in an environment you did not write it in; failures there are invisible otherwise.
3. Environment-specific rendering and independent verification of a computed result: a harness never covers everything, so each fix should become a check.
4. Because inventing evidence would make the case study worthless.
5. Prompts, attempts, time, cost, what the reviewer looked at, and what was caught before commit.
