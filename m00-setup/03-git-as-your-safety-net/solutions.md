# Solutions: M00-03

Your wording will differ. What matters is the **evidence** and the **reasoning**.

## The reference run

Commands, in order, on a copy of the lab:

```bash
git init -b main && git add -A && git commit -m "baseline"
# write NOTES.md (uncommitted)
git switch -c tidy-up
git stash -u
python scripts/apply_bad_change.py
pytest                                   # 2 failed, 10 passed
git add -A && git commit -m "agent: tidy up (raw)"
# edit: amount_cents < 0  ->  <= 0 ;  return 1  ->  return 2
pytest                                   # 12 passed
git add -A && git commit -m "keep formatting, revert behaviour changes"
git stash pop && git add NOTES.md && git commit -m "add my notes"
# write REVIEW.md
git add -A && git commit -m "add review"
python check.py                          # Score: 16/16
```

## Reference `REVIEW.md`

```markdown
# Review of the agent's "tidy up"

## Kept

I kept the two wrapped long lines, the add_expense signature in expenses.py and the --file argument in cli.py. They only change layout, not what the code does, so the tests do not care.

## Reverted

I reverted the check that now let zero amounts through, and the exit code for bad input that changed from 2 to 1. Nobody asked for either, and both change behaviour that users and tests rely on.

## How I know

Two tests failed after the agent step, test_rejects_non_positive_amount and test_bad_amount_exits_2, and all twelve pass again. I read git diff HEAD~1 and saw only the two wrapped lines remain different.
```

**Why it is good:** it names the exact things kept and reverted, gives a reason for each, and cites evidence (named tests, a diff command) rather than "looks fine".

**What the check proves and does not:** it proves the tests pass, the two formatting hunks remain, the two behaviour lines are back, the history has a task branch with a raw checkpoint, and your notes survived. It cannot judge whether your reasoning is right; that is for you.

## Exercise 1
(a) formatting only. (b) **behaviour**: zero now passes. (c) formatting-like, but check that tests and other files still use the new name; it is only safe if everything changed consistently. (d) **behaviour**: output changed, even if you don't care. (e) **behaviour**: callers relying on the default change. *Why:* the question is "can any caller or test tell the difference?" If yes, it is behaviour.

## Exercise 2
`git revert` adds a commit that cancels the raw commit. In the reference run it applied cleanly and also removed the wrapped lines you had kept (the formatting came from that same commit). The behaviour lines were already fixed by your later commit; git saw both sides made the same change and did not complain. (In other histories an old revert can conflict; then you resolve it by hand.) Check with `pytest` and `git diff HEAD~1`. *Why:* `revert` is safe because nothing is rewritten.

## Exercise 3
`git stash` alone leaves new untracked files in place (they are not stashed); `git stash -u` takes them too. After `pop`, everything returns. *Why:* untracked files are not in git's index, so plain stash ignores them.

## Exercise 4
`git reflog` shows the commit's hash; `git switch -c rescue <hash>` brings it back. The uncommitted edit is gone for good. *Why:* git only remembers what was committed (or staged). This is the reason for step 6.

## Exercise 5
Many agents behave well on "tidy up"; some change behaviour. Either result is fine if you checked. A good table has one row per hunk with a verdict and a reason. The point is the process: checkpoint, run, read, sort.

## Challenge
Look for rules that are specific and checkable ("commit before every agent step", "never run `reset --hard` with a dirty tree"), not slogans ("be careful").

## Self-check answers
1. So the agent's exact output is saved while you decide what to keep; nothing is lost either way. *Revisit: Concepts, "Checkpoint commit".*
2. `git revert`: it adds a new commit and rewrites no history; `reset --hard` moves the branch and can discard work. *Revisit: Concepts, undo table.*
3. It includes untracked (new) files. *Revisit: Concepts, "Stash".*
4. Passing tests *and* a diff you read, showing every change was asked for. *Revisit: Walkthrough step 4.*
5. Agents run commands that can overwrite files; unsaved work has no copy anywhere. *Revisit: Concepts, "Never let an agent...".*
