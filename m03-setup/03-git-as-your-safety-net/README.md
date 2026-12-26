# M03-03 Git as your safety net

| | |
|---|---|
| **Objectives** | work on a branch per task; use small commits as checkpoints before and after each agent step; read a diff; undo an agent's change (`git restore`, `git revert`); protect uncommitted work with `git stash`; say why you never let an agent loose on work you haven't saved |
| **Prerequisites** | [M03-01](../01-choosing-an-agentic-editor/README.md), [M03-02](../02-the-same-task-twice/README.md); git basics (`add`, `commit`). If rusty, see AI Odyssey's lesson M00-07 (*Git and GitHub for learners*) in the [AI Odyssey repository](https://github.com/NirajTarway/ai-odyssey): this lesson does not re-teach it. |
| **Time** | about 60 to 90 minutes |
| **Tools** | Python 3.11+, git 2.23 or newer (for `git switch` and `git restore`), your agentic editor (optional in this lab) |

## Why it matters

An agent can change ten files in a minute. A human can't un-change them from memory. Git is the one tool that remembers exactly what was there before. With it, a bad agent run costs you a minute. Without it, a bad run can cost you your afternoon, or your uncommitted work.

## Intuition

Think of a video game. You save before the boss fight, not after. A commit is a save point. You make one **before** you ask an agent to do something, and one **right after**, so if the boss wins, you load the save.

### The picture

A commit before every agent step turns a mess into one command.

```mermaid
flowchart LR
  C["Commit: clean start"] --> A["Agent works"] --> D["Read the diff"]
  D -->|"good"| K["Commit"]
  D -->|"partly"| P["Keep some files, restore others"]
  D -->|"bad"| U["Restore everything"]
  P --> K
  K --> A
  U --> A
```

## Concepts

**Branch per task.** One task, one branch (`git switch -c tidy-up`). The main line stays clean, and throwing the whole attempt away is `git switch main` and `git branch -D tidy-up`.

**Checkpoint commit.** A commit made *because you might want to come back*, not because the work is good. Commit before an agent step (so you can return), and commit right after it, **even if it is broken** (so the agent's exact output is kept while you decide what to do). A messy history of honest checkpoints beats a tidy history with lost work. You can always tidy up later.

**Reading a diff.** `git diff` shows what changed in the working tree; `git diff --stat` summarises it; `git diff HEAD~1` compares with the previous commit. Editors show the same thing side by side. Read it the way you would read a colleague's pull request: for each change ask *"was this asked for?"* Re-formatting and renames are noise that can hide behaviour changes.

**Undoing, from gentlest to roughest:**

| Situation | Command | Safe? |
|---|---|---|
| Throw away uncommitted edits to one file | `git restore <file>` | **Destroys** those edits; there is no undo |
| Undo a commit, keeping history | `git revert <commit>` | Safe: adds a new commit that cancels the old one |
| Move the branch back and drop commits | `git reset --hard <commit>` | **Destroys** uncommitted work; avoid until you are confident |
| Park uncommitted work temporarily | `git stash -u`, later `git stash pop` | Safe |

Because you checkpointed, `git restore` costs nothing: whatever you restore is already in a commit.

**Stash.** `git stash -u` puts your uncommitted work, including new files, in a drawer and gives you a clean tree. `git stash pop` brings it back. Use it when you have work you care about and want to run an agent anyway. Better still: just commit it first.

**Never let an agent work on top of uncommitted work you care about.** Agents run `git restore`, `git checkout` and `git reset` themselves, or rewrite files wholesale. If your only copy of an idea is an unsaved edit, one command can erase it. Commit or stash first.

## Walkthrough (an example; agent output varies from run to run)

Priya wants to tidy Tally. She has an unfinished note about her next feature, uncommitted.

**1. Before.** She runs `git switch -c tidy-up` and `git stash -u`. Her notes are in the drawer; the tree is clean.

> **Prompt (You → Agent):** Tidy up the code in src/tally. Keep behaviour the same.

**2. After.** The agent says "Tidy-up complete: improved formatting and simplified validation." She doesn't take its word. She runs `pytest`:

> **Example output:** `2 failed, 10 passed`

**3. Checkpoint.** `git add -A`, then `git commit -m "agent: tidy up (raw)"`. The broken state is saved, not lost.

**4. Read the diff.** Four changes, two files:

| Change | Verdict | Why |
|---|---|---|
| Long function signature wrapped over several lines | keep | layout only |
| Long `add_argument(...)` call wrapped | keep | layout only |
| `amount_cents <= 0` became `amount_cents < 0` | **revert** | "simplified validation" changed behaviour: zero is now accepted |
| exit code `2` became `1` | **revert** | nobody asked; scripts that read the exit code would break |

**5. Fix and prove.** She edits the two lines back, `pytest` shows `12 passed`, and she commits. Then `git stash pop` returns her notes.

**6. Record.** She writes `REVIEW.md`: kept, reverted, and how she knows.

What the agent said ("Keep behaviour the same") and what it did were different. The tests and the diff caught it; its own summary didn't.

## In your tool

Everything in this lesson is plain git, which is the same in every tool. Checked on **2026-12-23** with git 2.50 on Windows. Editor-specific features (a checkpoint, undo or "revert hunk" button in your editor) differ and were **not checked** for this lesson: look in your editor's documentation, and treat them as a convenience, not a replacement for git commits.

| | Claude Code | Cursor | VS Code (GitHub Copilot) |
|---|---|---|---|
| Where to see the diff | `git diff` in the terminal | the editor's diff view, or `git diff` | Source Control view, or `git diff` |
| Where your safety net lives | git commits | git commits | git commits |

Other agentic editors: whatever its own undo offers, make git commits yourself.

## Common mistakes

1. **No commit before the agent step.** Then "undo" means hoping the editor remembers.
2. **Committing only when the result is good.** Then the broken-but-informative output is gone. Commit the checkpoint first, fix after.
3. **Trusting the agent's summary.** "Tidy-up complete" is a claim. `pytest` and `git diff` are evidence.
4. **Mixing formatting and behaviour in one commit.** Reviewers (including you) can't see the behaviour change inside the noise. Ask for them separately.
5. **Using `git reset --hard` or `git restore` to "clean up" with uncommitted work around.** Look at `git status` first.
6. **Working on `main`.** A branch makes "throw it all away" one command.
7. **Reverting everything because part is bad.** Sort the changes. Keep what is good.

<details>
<summary>Optional deep dive: git's undo net, the reflog</summary>

Even after a `reset --hard`, git usually remembers where the branch used to be: `git reflog` lists recent positions of `HEAD`, and `git switch -c rescue <hash>` gets you back. It only helps for **committed** work. Uncommitted edits destroyed by `restore` or `reset --hard` are not in the reflog. That is the whole reason for committing a checkpoint first.
</details>

## Summary and key takeaways

- **Branch per task; commit before and after every agent step**, even a broken result.
- **Never trust the summary:** run the tests, read the diff, and ask of each change "was it asked for?"
- **Keep the good, undo the bad.** Sort changes instead of reverting everything.
- `git revert` is safe history; `git restore` and `git reset --hard` destroy uncommitted work.
- **Stash or commit** your own unsaved work before an agent touches the repo.
- Write down what you kept, what you reverted and how you know: that is a review.

## Further reading

- Pro Git book, [Git Basics: undoing things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) and [Stashing and cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)
- Simon Willison, [Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) (the chapter on using Git with agents)
- Git documentation: [git-restore](https://git-scm.com/docs/git-restore), [git-revert](https://git-scm.com/docs/git-revert)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (verification and commits)

## Navigation

**See also:** [M01-07 Git and GitHub for projects](../../m01-python/07-git-and-github-for-projects/README.md) covers `.gitignore`, small commits and leaked secrets in more depth.

Previous: [M03-02 The same task twice](../02-the-same-task-twice/README.md) · Module: [M03](../README.md) · Next: [M04-01 What agentic engineering is](../../m04-introduction/01-what-agentic-engineering-is/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M03](../../study/interview/m03.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
