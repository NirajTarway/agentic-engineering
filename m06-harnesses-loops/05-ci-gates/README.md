# M06-05 CI gates: checks nobody can skip

| | |
|---|---|
| **Objectives** | explain what continuous integration adds to local checks; write a GitHub Actions workflow that runs tests, linter and type checker; test the workflow by breaking things; explain what makes a CI check mandatory and what it still cannot prove |
| **Prerequisites** | [M06-01](../01-tests-as-definition-of-done/README.md), [M06-03](../03-static-checks/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git; optionally a GitHub account |

## Why it matters

Local checks depend on someone running them. An agent that says "done" might not have, might have run only some, or might have edited the checks. **Continuous integration (CI)** runs the same checks on a clean machine for every push and pull request, and with branch protection a red result **blocks the merge**. For agent work it is the gate that does not depend on anyone's honesty or memory.

## Intuition

The airport metal detector does not ask passengers whether they are carrying anything. Everyone goes through, on every trip, the same way. CI is that for code.

### The picture

The same checks on a clean machine, for every change.

```mermaid
flowchart LR
  P["Pull request"] --> C["Clean machine"] --> L["Lint"] & Y["Types"] & T["Tests"]
  L & Y & T --> G{"All required checks pass?"}
  G -->|no| F["Merge is blocked"] --> P
  G -->|yes| R["A person reviews"] --> M["Merge"]
```

## Concepts

**Workflow.** A YAML file in `.github/workflows/` describing: **when** to run (`on:`), **where** (`runs-on:`, a runner such as `ubuntu-latest`) and **what** (`jobs:` made of `steps:`). A step either **uses** a ready-made action (`uses: actions/checkout@vN`) or **runs** a shell command (`run: pytest`).

```yaml
on:
  push:
  pull_request:
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: echo "your commands go here"
```

**The usual shape for Python.** Check out the code; set up Python; install requirements; run linter, type checker, tests, each as its own step so the failure points at the cause. If any command exits non-zero, the step fails and the job stops.

**Gates must be able to fail.** `continue-on-error: true`, `|| true` and `exit 0` make a red step green. Agents add them to "fix" a build. Review every change to workflow files like a change to the tests (M06-06).

**Required checks.** A workflow only *reports* a status. To make it **block** merges, the repository's branch protection (or a ruleset) must mark the check as **required**. Without that, a red pull request can still be merged.

**Rehearse locally.** You cannot run GitHub's machines yourself, but you can run the same commands locally (`ci_local.py` does so for the `run:` steps). It will not catch differences between your computer and the runner, but it catches most mistakes before you push, and it lets the lab work without an account.

**Security.** Workflows run code with repository permissions. Keep secrets out of logs; avoid `pull_request_target` with untrusted code; pin and choose third-party actions deliberately; keep permissions minimal.

**Limits.** CI proves the checks passed on a clean machine. It does not prove the tests are good (M06-01), that the behaviour is what you wanted (M06-02), or that the change is wise (M06-07).

## Walkthrough (an example; agent output varies)

Omar asks an agent for a CI workflow. The draft has checkout, setup, install and one step: `pytest || true`. He reads it, spots the `|| true` ("tests always pass?"), and removes it. He adds ruff and mypy steps, then rehearses: `python ci_local.py` is green. He adds an unused import and a type error and a wrong calculation, one at a time; each turns the run red at the right step. He logs all three.

On GitHub he opens a pull request with the wrong calculation and sees a red cross, but the **Merge** button is still available. The workflow reports; it does not block. He opens the branch protection settings and marks the job as required. Now the button is disabled.

## In your tool

Checked on **2026-12-23**, partly, against the official pages:

- **GitHub Actions:** workflow files live in `.github/workflows/*.yml`; `on: push` is the documented single-event form; the `runs-on: ubuntu-latest` form is shown in the workflow-syntax page. The `actions/setup-python` README's basic example used `actions/checkout@v7`, `actions/setup-python@v7` and `python-version: '3.13'`, and documents `cache: 'pip'`. An earlier look at the GitHub quickstart showed `actions/checkout@v6`: **version numbers change, so look up the current ones.** The bare `on: pull_request` form and the exact path to the branch-protection setting ("Require status checks to pass before merging") were **not** confirmed on a page; check the current documentation. For costs and limits, check GitHub's current terms.
- **Editors:** nothing editor-specific is needed; any editor can create the YAML file. An agent in any tool can draft it, and **you** review it.
- **Cursor:** not checked (and not relevant here).

Pages: [Workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions), [actions/setup-python](https://github.com/actions/setup-python).

## Common mistakes

1. **A gate that cannot fail** (`|| true`, `continue-on-error`).
2. **Never testing the workflow.** Break something to see it go red.
3. **Not marking the check required.** Red does not block by itself.
4. **Letting an agent edit the workflow unreviewed.** It can weaken the gate.
5. **Copying versions from memory.** Look up the current action versions.
6. **Putting secrets in workflow files or logs.**
7. **Believing green means correct.** It means the checks passed.

<details>
<summary>Optional deep dive: protecting the gate itself</summary>

If an agent can edit `.github/workflows/` and the tests, it can weaken the gate in the same pull request that needs it. Options: require human review for changes to those paths (for example with a `CODEOWNERS` file and required reviews), keep them in a protected folder, and read those diffs first. None is perfect; the aim is to make weakening the gate visible.
</details>

## Summary and key takeaways

- **CI** runs the same checks on a clean machine, every time.
- A workflow has triggers, a runner and steps; each tool gets its own step.
- A gate must be able to fail: watch for `|| true` and `continue-on-error`.
- **Break things on purpose** to prove each gate works.
- A check **blocks** merges only when it is marked **required**.
- Green means the checks passed, not that the work is right.

## Further reading

- GitHub Docs: [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [actions/setup-python](https://github.com/actions/setup-python) (current version and caching)
- GitHub Docs: search "protected branches" for the current branch protection settings

## Navigation

Previous: [M06-04 Sandboxes, permissions and secrets](../04-sandboxes-and-permissions/README.md) · Module: [M06](../README.md) · Next: [M06-06 Loops and stop conditions](../06-loops-and-stop-conditions/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
