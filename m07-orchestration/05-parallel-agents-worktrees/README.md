# M07-05 Parallel agents: git worktrees, branches and merge conflicts

| | |
|---|---|
| **Objectives** | run agents in parallel without them overwriting each other, using a branch and a worktree per agent; choose tasks that touch different files; merge, resolve a conflict and verify the logic; clean up |
| **Prerequisites** | [M07-01](../01-when-one-agent-isnt-enough/README.md), [M06-05](../../m06-harnesses-loops/05-ci-gates/README.md), [M03-03](../../m03-setup/03-git-as-your-safety-net/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git (with `git worktree`), pytest, your agentic editor |

## Why it matters

M07-01 said: parallel agents pay off only when the parts are independent and long enough to repay the overhead. When they do, the practical problem is **keeping them apart while they work and putting their work back together afterwards**. Git already solves this: one branch per agent, and a worktree so each branch has its own folder.

## Intuition

Two editors working on one manuscript on the same sheet of paper tear it. Give each their own photocopy of the chapter (a worktree), let them mark it up, and have an editor-in-chief fold the changes together, then read the result as a whole, because two correct edits can still contradict each other.

### The picture

One branch and one folder per agent. A clean merge still needs a test of the combination.

```mermaid
flowchart LR
  M["main"] --> W1["Worktree A on branch A"] --> R1["Review A"]
  M --> W2["Worktree B on branch B"] --> R2["Review B"]
  R1 --> G["Merge one at a time"]
  R2 --> G
  G --> T{"Do integration tests pass on the combination?"}
  T -->|yes| D["Done: remove the worktrees"]
  T -->|no| F["Semantic conflict: read both sides and fix"] --> T
```

## Concepts

**Branch per agent.** Each agent's work lives on its own branch (`feature-a`), so its commits are separate, reviewable, and droppable.

**Worktree per agent.** A **git worktree** is an additional working folder tied to the same repository, with a different branch checked out. Commands:

```bash
git worktree add ../proj-a -b feature-a   # new folder, new branch
git worktree list                          # all the working folders
git worktree remove ../proj-a              # clean up (the branch stays)
```

Each agent opens **its own folder**: its files, its branch, no interference. They share history, so merging is ordinary git.

**Choosing tasks.** Good: different files, different modules, no shared decisions. Bad: the same function, the same configuration, the same schema. The more overlap, the more time you spend merging, and the less parallel pays (M07-01).

**Merging.** On `main`: `git merge feature-a`, then `git merge feature-b`. The first may fast-forward. The second, if both changed the same lines, **conflicts**: git marks the file with `<<<<<<<`, `=======` and `>>>>>>>` around the two versions. You choose what the file should say, remove the markers, `git add` the file and `git commit`.

**Textual versus semantic conflicts.** Git only sees text. Two changes to different lines merge "cleanly" even if one renames something the other uses, or both are right alone and wrong together (here, **sort then limit** versus limit then sort). So the step after every merge is an **integration test**: run the whole test suite and an acceptance test for the combination.

**Who resolves conflicts?** You can ask an agent to resolve, but you review the result: a conflict is exactly where two intentions collide, and the decision about what should win is yours.

**Clean up.** Remove worktrees when done (`git worktree remove`). Keep the branches until the work is reviewed and released; then delete them.

**Shared files.** Notes shared between agents (M07-03) conflict if both append to one file. Use one file per branch or task.

## Walkthrough (an example; agent output varies)

Lena starts two agents in `proj-a` and `proj-b`: one adds `list --sort amount`, the other `list --limit N`. Both finish. She reviews each diff on its own. On `main` she merges `feature-a` (fast-forward) and `feature-b`: a conflict in `cli.py`, in the parser lines and in the printing loop.

She reads both sides and keeps both options. For the loop she has to choose an order, and picks sort-then-limit, because "the two biggest" is what a user means. She commits the merge and runs the tests, all green, then the combined acceptance test, also green: `list --sort amount --limit 2` shows the two biggest. Had she put limit first, the unit tests would still have passed; only the combined test would have caught it. She removes the worktrees and logs the merge.

## In your tool

Worktrees are plain git, so everything above works in any editor: open each worktree folder in its own window or terminal. Some tools can create worktrees for you. **Checked on 2026-12-23**, partly: the Claude Code sub-agent documentation lists an `isolation` field whose value `worktree` runs a sub-agent in a temporary git worktree (seen on the [sub-agents page](https://code.claude.com/docs/en/sub-agents)); other tools' worktree features were **not checked**, and **Cursor was not checked**. The git commands in this lesson were run by the lab (git's own documentation: [git-worktree](https://git-scm.com/docs/git-worktree)).

## Common mistakes

1. **Two agents in one folder.**
2. **Tasks that touch the same lines**, then surprise at the conflict.
3. **Merging without reading** each branch's diff first.
4. **Resolving a conflict by taking one side** because it is quicker.
5. **Trusting a clean merge** without the full tests.
6. **Leaving worktrees behind.**
7. **Skipping the integration test for the combination.**

<details>
<summary>Optional deep dive: merge or rebase</summary>

A merge keeps the true shape of parallel work (two lines joining); a rebase replays one branch's commits on top of another for a straight history, resolving conflicts once per replayed commit. Rebase rewrites history, so do not do it on branches others use. For agent work, a merge is simpler and keeps each agent's commits recognisable.
</details>

## Summary and key takeaways

- **One branch and one worktree per agent**; each agent works only in its own folder.
- Pick tasks that touch **different files**; heavy overlap erases the benefit.
- On conflict, **read both sides** and decide; then **test the combination**.
- A clean merge is not a correct merge: run the **integration tests**.
- Remove worktrees when done; keep branches until reviewed.

## Further reading

- Git documentation: [git-worktree](https://git-scm.com/docs/git-worktree) and [git-merge](https://git-scm.com/docs/git-merge)
- Claude Code docs: [Sub-agents](https://code.claude.com/docs/en/sub-agents) (the `isolation` field)

## Navigation

Previous: [M07-04 Tools and MCP in practice](../04-tools-and-mcp-in-practice/README.md) · Module: [M07](../README.md) · Next: [M07-06 Agents in automation](../06-agents-in-automation/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
