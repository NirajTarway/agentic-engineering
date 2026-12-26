# M01-07 Git and GitHub for projects

| | |
|---|---|
| **Objectives** | read a history; write a `.gitignore`; make small commits with specific messages; stage in parts; undo with `reset --soft` (unpushed) or `revert` (pushed); branch and push; explain why a leaked secret must be *rotated*, not just deleted |
| **Prerequisites** | [M01-03](../03-a-modern-project/README.md) (a project to put in a repository); `git` installed (2.28+) |
| **Time** | about 2 hours |
| **Tools** | git; a GitHub account is useful but the lab uses a local "remote" |

## Why it matters

Git is the undo button for agent work: an agent that edits twenty files is only safe to run if you can see exactly what changed and go back. It is also where agents do the most quiet damage: committing `.env`, committing a generated folder, or burying one real change inside "update". The lessons in [M03-03](../../m03-setup/03-git-as-your-safety-net/README.md) use Git as a safety net; this lesson makes sure the repository you hand to an agent is worth protecting.

## Intuition

A repository is a lab notebook that nobody can erase. That is its strength (you can always go back) and its danger (anything you ever wrote in it, including a password, stays readable). So you decide *what* goes in before it goes in, and you write each entry so that a stranger, or you in six months, understands it.

### The picture

Where a change lives on its way to others, and where a secret must be stopped.

```mermaid
flowchart LR
  W["Working folder"] -->|"git add"| S["Staged"] -->|"git commit"| H["Local history"] -->|"git push"| R["GitHub"]
  R --> PR["Pull request and checks"] --> M["main"]
  K["Secret in a file"] -.->|"stop here: .gitignore"| W
```

## Concepts

**Commit.** A saved snapshot plus a message. Small commits (one idea each) with specific messages ("Add search function for notes", not "update") make history something you can read, review and undo piece by piece.

**Working tree, staging area, repository.** You edit files (working tree), choose what goes into the next snapshot with `git add` (staging area), and `git commit` saves it. `git add <file>` and `git add -p` (choose parts of a file) let you stage deliberately. `git status` and `git diff` show what you are about to commit: look at them *every time*.

**`.gitignore`.** A list of patterns Git should not track: secrets (`.env`), generated files (`__pycache__/`, `*.pyc`, `dist/`), the virtual environment (`.venv/`), big local data. It only affects files *not yet tracked*: a file already committed stays in the history.

**Branch.** A movable label on a line of commits. Work on a branch (`git switch -c add-search`), keep `main` clean, and merge when reviewed. On GitHub the review happens in a *pull request*.

**Remote.** Another copy of the repository (GitHub is a remote). `git push` sends your commits; `git pull` fetches others'. The lab uses a folder on your own computer as the remote; the commands are identical.

**Undo, two kinds.** `git reset --soft <commit>` moves your branch back and keeps your changes: it **rewrites history**, so use it only for commits *nobody else has*. `git revert <commit>` adds a new commit that undoes an old one: safe for anything pushed.

**Secrets.** Git never forgets. Deleting `.env` in a new commit leaves it in the old commit. The first response to a pushed secret is to **rotate** it (revoke it at the provider, issue a new one). Cleaning the history is a second, optional step. Prevention is cheap: `.gitignore` *before* the first commit, a `.env.example` with fake values, and a look at `git status` before every `git add`.

**Do not rewrite shared history.** `reset`, `rebase` and `push --force` on commits others already have causes pain. Rewrite only your own unpushed work.

**Your identity.** Commits carry a name and email, and on a public repository they are public. `git config user.email` can be set to the "noreply" address GitHub offers. This lab uses a throwaway one.

## Walkthrough (an example; agent output varies from run to run)

Kofi asks an agent to "set up git for this project and commit it". The agent runs `git init`, `git add -A`, `git commit -m "Initial commit"`. Kofi runs `git show --stat HEAD` before pushing and sees 214 files: his `.venv/`, a `__pycache__`, a 40 MB data export and a `.env` with a real key.

He does not just delete them in a second commit. He moves the branch back to before the commit (`git reset --soft HEAD~1`, then `git reset`, nothing was pushed), writes a `.gitignore`, and makes three commits: the ignore file, the package, the tests. `git status` shows only what he meant to commit. He pushes. The real key, which sat in a file on his disk for ten minutes with an agent that could read it, he rotates anyway, because he cannot be sure no tool logged it.

The agent ran the commands. Kofi decided what belonged in the history, and he checked before pushing.

## In your tool

Git is a plain command-line tool, so this is the same in every editor; editors and GitHub's desktop apps show the same operations as buttons. Agents will run `git` for you. The habit that matters: ask for `git status` and `git diff --stat` *before* each commit, and read them.

| | |
|---|---|
| What changed? | `git status`, `git diff`, `git diff --stat` |
| Stage | `git add <file>`, `git add -p` |
| Save | `git commit -m "specific message"` |
| History | `git log --oneline`, `git show --stat <commit>` |
| Branch | `git switch -c <name>` |
| Share | `git push -u origin <branch>` |
| Undo (unpushed) | `git reset --soft HEAD~1` |
| Undo (pushed) | `git revert <commit>` |
| Find a string in history | `git log --all -S "text" --oneline` |

Checked on 2026-12-25 by running git 2.50.1 on Windows (commands are stable across versions; `git switch` needs 2.23+, the lab's `git init -b` needs 2.28+). GitHub's website features (pull requests, secret scanning, push protection) are mentioned from general knowledge and were not re-checked for this lesson.

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| `git checkout -b feature` | `checkout` does too many things | `git switch -c feature` |
| `git add .` without looking | sweeps in junk and secrets | `git status`, then `git add <file>` |
| committing "wip", "fix", "asdf" | history that nobody can read | one idea per commit, a specific message |
| `master` as the default name | the default has moved | `main` (`git init -b main`) |
| passwords in the remote URL or the repo | leaks | SSH keys or a credential helper; secrets in environment variables |

## Common mistakes

- **Ignoring after committing.** Adding `.env` to `.gitignore` does not remove it from history.
- **Treating "I deleted it" as "it is gone".** The old commit still holds it.
- **Rewriting what was already pushed.** Use `revert`, not `reset` and force-push.
- **A giant first commit.** Hard to review and impossible to undo in parts.
- **Trusting an agent's `git add -A`.** Read `git status` and `git show --stat` before you push.

<details>
<summary>Optional deep dive: really removing a key from history</summary>

If a secret was pushed, first rotate it. Cleaning afterwards is possible with a tool such as `git filter-repo`, which rewrites every commit, followed by a force-push and asking everyone to re-clone. Copies, forks and caches may still exist, which is why rotation, not cleaning, is the real fix. Hosting sites also offer secret scanning that can block a push containing a recognisable key; turn it on where you can.
</details>

## Summary

- Decide what goes into a repository before it goes in: `.gitignore` first, secrets never.
- Small commits with specific messages make agent changes reviewable and reversible.
- `reset --soft` for your own unpushed commits, `revert` for anything shared.
- A pushed secret is a dead secret only after you rotate it.
- Always read `git status` and `git diff --stat` before committing what an agent did.

## Lab

[`lab/`](lab/README.md): a script builds a messy local repository (a fake key, caches, a big file, commits called "wip" and "asdf"). You clean it up, push it to a pretend GitHub, open a feature branch, and write a note on what you would do if the key had been pushed. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Pro Git, the free book](https://git-scm.com/book/en/v2) (official).
- [GitHub Docs: removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
- [GitHub Docs: about secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning).
- [`git filter-repo`](https://github.com/newren/git-filter-repo) (the recommended tool for rewriting pushed history).
- AI Odyssey's lesson M00-07 *Git and GitHub for learners*, in the [AI Odyssey repository](https://github.com/NirajTarway/ai-odyssey), if you need the very first steps.

**See also:** [M03-03 Git as your safety net](../../m03-setup/03-git-as-your-safety-net/README.md) uses Git to undo agent changes; AI Odyssey [M00-07 Git and GitHub for learners](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/07-git-github) covers the very first steps.

Previous: [M01-06 Code quality: ruff and mypy](../06-code-quality-ruff-and-mypy/README.md) · Module: [M01](../README.md) · Next: [M01-08 Packaging and distribution](../08-packaging-and-distribution/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
