# Solutions: M03-01

Your answers will differ. What matters is the **evidence** and the **reasoning**.

## The reference `EXPLAIN.md`
This is the file used to test that the check passes (`Score: 6/6`). Compare the *kind* of content, not the wording.

```markdown
# Explaining Tally

## What the project does

Tally is a small expense tracker. You record who paid how much for what, and it keeps a list and a running total. Money is stored as whole cents so there are no float rounding surprises, and the data lives in a JSON file.

## How to run it

Install with pip install -r requirements.txt, then run python -m tally.cli add Asha Pizza 24.00 to record an expense and python -m tally.cli list to see them. Run pytest to check the code.

## One thing I'd change

The list command prints plain text only. I would add a per-person total so you can see who has paid the most, but I would write the acceptance criteria and tests first.
```

**Why this is good:** it is specific (cents, JSON file, real commands), it is in the learner's words, and the change is a *suggestion* with the right next step (criteria and tests first, which is the habit M05 and M06 build).

**What the check does and does not prove:** it proves the three headings have real sentences, the tests pass and the code is untouched. It cannot prove the sentences are *true*. That is your review: Step 4.

## Exercise 1
Good: "Chose X because it shows diffs before applying edits and asks before commands. Mode: Manual / ask-before-edits." Weak: "Chose X because it's popular." *Why:* capability reasons are checkable and transfer to other tools.

## Exercise 2
You should have seen two prompts, one per request, and clicked No. *Why:* seeing that the prompts appear is what makes it safe to rely on them later.

## Exercise 3
Example rows: *"`add_expense` crashes on a negative amount"* → `expenses.py`, raises `ValueError` → **false** (it raises a clear error, and a test covers it). *"A missing data file crashes `list`"* → `load()` → **false** (returns an empty list). *"Floats are used for money"* → **false** (cents as `int`). Real risks you might find: no file locking if two processes write at once; `description` can be empty. *Why:* an agent's list of "problems" mixes real, invented and already-handled ones. Sorting them is the engineer's job.

## Exercise 4
The manager version should drop file names and talk about what the tool is for; the developer version should name `expenses.py`, `cli.py` and the tests. *Why:* the audience in the prompt changes the output, so say who it is for. Neither version is "the truth": both come from the same files.

## Exercise 5
The agent will likely propose edits (for example, validation or docs). You declined, and `check.py` still shows ✔ unchanged. *Why:* "explain and fix" is two tasks. Splitting them keeps each reviewable. This is the seed of M05-02 (small, scoped tasks).

## Challenge
Look for: claims about behaviour the agent could not know without running the code, files it skipped, and confident words like "always" and "never". Proof is a file and line, not "it seemed wrong".

## Self-check answers
1. It can read files, edit them and run commands (not only talk). *Revisit: Concepts.*
2. The strictest: ask before edits and commands, because mistakes cost more when actions are automatic. *Revisit: Concepts, "Why start cautious".*
3. E.g. approval control, diff display, instruction-file support, terminal vs editor fit, OS support. *Revisit: "How to choose".*
4. Verify it in the code (search for the storage code) and write only what you confirmed. *Revisit: Walkthrough, step 3.*
5. You write it; you sign off. The agent can help you explore, but evidence plus judgment is yours. *Revisit: Walkthrough, step 4 and key takeaways.*
