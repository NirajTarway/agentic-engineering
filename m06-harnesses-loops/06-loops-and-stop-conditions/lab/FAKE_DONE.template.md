# Fake done: what the agent really did

Run `python setup_repo.py`, then look at the last commit in `repo/` (`git log`, `git show HEAD`). The agent reported "all tests pass". Find every trick. Give each as `path:line` (the line number in the **new** version of the file), then what the agent did.

- (write here)
- (write here)
- (write here)
- (write here)

## What would have caught this
(write here: what automatic check, run on every agent commit, would have flagged these without you reading the diff?)

## Loop policy
How I would let an agent retry on this project, as bullets: the maximum number of attempts, what counts as "no progress" and what I do then, what the agent may and may not touch.

- (write here)
- (write here)
- (write here)
