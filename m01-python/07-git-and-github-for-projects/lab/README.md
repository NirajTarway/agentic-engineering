# Lab: rescue a messy repository

`setup_repo.py` builds a practice repository with six commits ("Initial commit", then "wip", "fix", "asdf", "update", "stuff"). History contains a **fake** key (`sk-FAKE-for-lab-only`) in a `.env` file, Python cache files and a 1.4 MB data file, and **nothing has been pushed**. You clean it up, push it to a local "remote" (a bare repository standing in for GitHub), and open a feature branch.

Everything happens inside the `playground/` folder. The lab uses a throwaway identity (`Lab Learner`, `learner@example.invalid`), so your own name and email never enter the history. You need `git` 2.28 or newer (`git --version`).

## Setup

```bash
python setup_repo.py          # builds playground/work and playground/remote.git
cd playground/work
git log --oneline             # look at the mess
```

(Optional: `uv venv` and `uv pip install -r requirements.txt` if you want to run the tests inside the repository.)

## Steps

1. **You:** read the history: `git log --oneline`, then `git show --stat HEAD~3` and `git ls-files`. Which commit added `.env`? Which added the data file?
2. **You: before cleaning, decide.** Write down which files should be tracked and which should not (secret, generated, big data).
3. **You:** the first commit (`Initial commit`) is clean. Move the branch pointer back to it but keep all the files: `git reset --soft <first-commit-hash>`, then `git reset` (unstages everything). Your files are untouched; the five messy commits are no longer on `main`.
4. **Agent (optional):** ask an agent for a `.gitignore` for this project. **You:** read it. It must cover `.env`, `__pycache__/`, `*.pyc`, `.venv/` and the data folder, and must *not* hide `src/` or `tests/`. Save it as `.gitignore` in `playground/work`.
5. **You:** make **three or more small commits** with specific messages: for example the `.gitignore`; the package (`pyproject.toml`, `src/notes/...`); the tests. Use `git add <file>` (not `git add .` before you have looked at `git status`). Check that `git status` shows nothing you do not want to commit.
6. **You:** `git push -u origin main`.
7. **You:** `git switch -c add-search`, add `src/notes/search.py` with a function `search(notes, term)` that returns the notes containing the term (an agent may write it; you read it), commit it, `git push -u origin add-search`, then `git switch main`.
8. **You:** copy `SECRET_NOTE.template.md` (in the lab folder, two levels up from `playground/work`) to `SECRET_NOTE.md` in the lab folder, and answer: *if the key had been pushed before you noticed, what would you do, and in what order?*
9. **You:** from the lab folder, run `python check.py`.

**What you should see:** `17/17 checks passed`. Right after `setup_repo.py` it shows `8/17`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| the fake secret appears in a commit | you added a *new* commit that deletes `.env`; the old commit still holds it. Redo step 3 |
| main does not track .env / caches | `git add -A` before the `.gitignore` existed; `git rm --cached <file>` and commit |
| all project files kept | a file went missing; `git status`, and compare with `git show <old-hash>:<path>` |
| each commit changes at most 4 files | split it with `git add <file>` (or `git add -p`) |
| every commit message is specific | `git commit --amend` is fine on unpushed commits |
| main has been pushed | `git push -u origin main` (check `git remote -v`) |
| remote contains the secret | you pushed before cleaning. Delete `playground` yourself (check its contents first), run `setup_repo.py` again, and redo the lab |
| the working folder is clean | `git status`: commit or `.gitignore` what it lists |
| add-search | the branch must be pushed and contain `src/notes/search.py` |
