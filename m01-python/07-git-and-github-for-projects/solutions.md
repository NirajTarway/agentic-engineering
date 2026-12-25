# Solutions: M01-07

## One full run (tested: setup shows 8/17; this sequence gives 17/17)

```bash
python setup_repo.py
cd playground/work
FIRST=$(git rev-list --max-parents=0 HEAD)     # the hash of "Initial commit"
git reset --soft "$FIRST"
git reset                                       # unstage everything; files stay on disk
```

Write `.gitignore`:

```text
# secrets and local config
.env
# Python
__pycache__/
*.pyc
.venv/
.pytest_cache/
# local data
data/
```

Then:

```bash
git add .gitignore
git commit -m "Add .gitignore for secrets, caches and local data"
git add pyproject.toml src/notes/__init__.py src/notes/core.py
git commit -m "Add notes package with add_note and count"
git add tests
git commit -m "Add tests for add_note and count"
git status --short                              # nothing left over
git push -u origin main

git switch -c add-search
# create src/notes/search.py (search(notes, term): notes containing the term, ignoring case)
git add src/notes/search.py
git commit -m "Add search function for notes"
git push -u origin add-search
git switch main
```

`.env` still exists on disk (it is ignored), but it is in no commit, so `git log --all -S sk-FAKE-for-lab-only` prints nothing.

On Windows PowerShell, use `$first = git rev-list --max-parents=0 HEAD` and `git reset --soft $first`.

## Reference `SECRET_NOTE.md`

```markdown
## If the key had already been pushed
Rotate first: revoke the old key at the provider and issue a new one, because anyone who cloned or saw the repository may already have copied it. Only then clean up the history, which is tidying and not security: rewriting history does not un-leak a key. Also check the provider's logs for any use of the old key.
```

Why `--soft` and not `filter-branch` or `rebase -i`? The history was local and tiny, so moving the branch back and re-committing is the simplest tool that works and is hard to get wrong. For a *pushed* history, other people have copies and the real fix is the rotation; tools such as `git filter-repo` exist, but they are a clean-up after the key is already dead.

## Exercise answers

1. `git add -p` shows each change ("hunk") and asks `y/n`. If you stage only one of two changes in the same file, `git status --short` then shows `MM`; for two files with one staged it shows `M ` and ` M`. Staging in parts lets one working session become two commits that each do one thing, which is what a reviewer needs.
2. `git reset --soft HEAD~1` removes the commit and leaves its changes staged: right for a commit nobody else has. `git revert HEAD` adds a *new* commit that undoes the old one and leaves history intact: right for anything already pushed, because rewriting shared history breaks other people's copies.
3. Output: two commits, the one that added the file and the one that deleted it (`-S` finds commits where the number of occurrences changed). The working tree is clean, but Git keeps every old version, so anyone with the repository can read the key. "The file is gone" is about the latest snapshot; "the key is gone" would need the key to stop working.
4. A good commit changes one thing, has a message that says what and why, and touches no generated files, no `.env`, no unrelated reformatting. Watch for `git add -A` sweeping in cache folders, lock files, or other edits the agent made "while there".
5. A good description names the change in a line, explains why it exists, says how you tested it (command and result), and says what is deliberately not included. Each claim should be backed by the `--stat`: if you say "only adds search", the stat should show one new source file (and a test, if you wrote one).

## Self-check

1. Small, specific commits are reviewable and revertible one at a time; an agent can produce a large change in one go, so *you* split and name it, otherwise the history is "update" ten times.
2. `reset --soft` moves the branch pointer back and keeps the changes: it rewrites history, so it is for unpushed work only. `revert` adds an undoing commit: safe on pushed history.
3. The old commit still contains the file, and anyone with the repository can read it. Ignoring only affects *untracked* files from now on.
4. Rotate (revoke and replace) the key. Cleaning the history comes after.
5. The file list (`--stat`), the content of anything unexpected, and the message. Then run the tests yourself.
