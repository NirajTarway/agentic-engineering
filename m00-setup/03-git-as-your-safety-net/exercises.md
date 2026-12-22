# Exercises: M00-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): classify changes
For each, say *formatting only* or *behaviour*, and why: (a) a long line wrapped; (b) `<=` changed to `<`; (c) a variable renamed everywhere; (d) a `print` removed; (e) a default argument value changed. **Evidence:** `EX1.md` with one line each.

## Exercise 2 (easy): undo with `git revert`
On a new branch from your finished lab, run `git revert --no-edit <hash of the "agent: tidy up (raw)" commit>`. **Evidence:** `git log --oneline` output, and a sentence on what the revert did to the formatting you had kept (look at `git diff HEAD~1`).

## Exercise 3 (medium): stash round trip
Edit a file without committing, run `git stash`, confirm the tree is clean, switch branches and back, then `git stash pop`. Do the same with a **new** file, with and without `-u`. **Evidence:** what each command printed, and which one left the new file behind.

## Exercise 4 (medium): rescue a mistake
On a throw-away branch, commit something, run `git reset --hard HEAD~1`, then recover the commit with `git reflog`. Try the same with an **uncommitted** edit and `git restore`. **Evidence:** commands and outcomes; one sentence on why one can be recovered and the other can't.

## Exercise 5 (hard): the real agent
Reset to the baseline. Give your real agent the prompt *"Tidy up the code in src/tally. Keep behaviour the same."* (strictest approval mode). Before it runs, commit a checkpoint; after, commit the raw result. **Evidence:** `pytest` result, a table in `EX5.md` of every change it made sorted into keep and revert, and whether it changed behaviour. (It may not! Report what happened.)

## Challenge
Write a **one-page personal git protocol for agent work** (when you branch, when you checkpoint, what you check before keeping a change, when you stash, what you never run), in your own words, based on what went wrong or nearly went wrong in these exercises. **Evidence:** `MY-GIT-RULES.md`.

## Self-check (5 questions)
1. Why commit the agent's output even if it is broken?
2. Which is safer for undoing a commit that others might have seen: `git revert` or `git reset --hard`? Why?
3. What does `git stash -u` do that `git stash` does not?
4. An agent says "tidy-up complete, behaviour unchanged." What two pieces of evidence do you want?
5. Why shouldn't you run an agent on top of uncommitted work you care about?
