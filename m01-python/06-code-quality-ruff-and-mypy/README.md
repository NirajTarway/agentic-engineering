# M01-06 Code quality: ruff and mypy

| | |
|---|---|
| **Objectives** | say what a linter, a formatter and a type checker each catch; configure ruff and mypy in `pyproject.toml`; read each finding and decide *fix, ignore with a reason, or change the rule*; run every check with one command that can really fail |
| **Prerequisites** | [M01-04](../04-typed-readable-python/README.md) (types); [M01-05](../05-testing-with-pytest/README.md) (tests); [M01-03](../03-a-modern-project/README.md) (`pyproject.toml`) |
| **Time** | about 2 hours |
| **Tools** | Python 3.11+, ruff (tested with 0.17.8), mypy (2.5.0), pytest |

## Why it matters

Tests tell you the code does what you thought of. Static checks tell you, in a second and without running anything, about the mistakes you did **not** think of: an unused import, a shared default list, a possible `None` passed to `round()`. They are the fastest feedback an agent can get, so an agent that runs them after every change corrects itself before you ever see the mistake. (M06-03 puts these tools into an agent's loop; this lesson is the mechanics.)

## Intuition

A spell-checker, a style guide and a fact-checker are three different jobs. The spell-checker (**linter**) finds probable mistakes. The style guide (**formatter**) removes arguments about layout. The fact-checker (**type checker**) finds claims that contradict each other. None of them can tell you whether the essay is any good (that is review), but together they remove a whole class of embarrassment cheaply.

### The picture

Three quick tools before the slow one, all behind one command.

```mermaid
flowchart LR
  C["One command"] --> F["Format"] --> L["Lint: ruff"] --> T["Types: mypy"] --> P["Tests: pytest"] --> G["Green: ready to review"]
  L -->|"finding"| X["Fix the cause; silence only with a reason"]
  T -->|"finding"| X
  X --> C
```

## Concepts

**Linter.** Reads code without running it and reports patterns that are probably bugs or bad style, each with a **rule code** (for example `F401`: imported but unused). `ruff check` is a linter.

**Formatter.** Rewrites code into one standard layout (quotes, spacing, line breaks). `ruff format` rewrites; `ruff format --check` only reports. Formatting is never a matter of taste in a team: the tool decides.

**Type checker.** Verifies that the type hints agree with each other (M01-04). `mypy` is one; `pyright` is another.

**One tool for lint and format.** ruff does both, and replaces what used to be several separate tools. It is fast enough to run on every save.

**Rule families.** Rules are grouped by letter. A few that matter here: `F` (pyflakes: unused imports, undefined names), `E` (pycodestyle errors), `I` (import sorting, `I001`), `B` (bugbear: likely bugs, such as `B006`, a mutable default argument), `UP` (upgrade: use modern syntax, such as `X | None` or f-strings), `A` (do not shadow built-in names, `A002`). Rule sets change between ruff versions: **choose yours explicitly** in the config instead of relying on the default. (With ruff 0.17.8 and no configuration, a run already reported `F401`, `I001`, `B006` and `UP` rules but not `A002`.)

**Configuration lives in `pyproject.toml`.**

```toml
[tool.ruff]
line-length = 88
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "A"]     # the families you choose
# ignore = ["E501"]                          # a specific rule, with a comment saying why

[tool.mypy]
strict = true
```

**Three honest answers to a finding.** *Fix it* (almost always). *Ignore it with a reason*, narrowly: one rule, one file or one line, with the code (`# noqa: F401  # re-exported`) or in the config with a comment. *Change the rule* if it does not fit your project, and write down why. What you must not do is silence a whole family or add `# type: ignore` to make the red go away: that deletes the signal.

**`--fix`.** `ruff check --fix` applies the automatic fixes it considers safe. Read the diff afterwards: an automated fix is still a change made by something that does not know your intent. Some fixes are labelled "unsafe" and are not applied without `--unsafe-fixes`.

**One command.** Running four tools by hand means someone forgets one. A single command (`python checks.py`, a `Makefile` target, or a CI step, see M06-05) that runs them all, and exits non-zero if **any** fails, is the project's definition of "clean". A check that can never fail is worse than none.

## Walkthrough (an example; agent output varies from run to run)

Priya adds tools to the `qualitylab` starter and asks an agent: "Set up ruff and mypy for this project, fix everything, and make `python checks.py` run them all."

> **Example agent output (abridged):** adds `[tool.ruff.lint] select = ["ALL"]` and `ignore = ["E", "F", "B", "UP", "A", "I"]`, a `checks.py` that runs `ruff check`, and `# type: ignore` on two lines. "All checks pass."

It *does* pass: because it selected everything and then ignored everything, and silenced mypy. She reads the config and the diff before running anything and sees:

- the families she cares about are all in the `ignore` list: the rules are off;
- `checks.py` runs only `ruff check`, so a type error and a formatting error would never fail;
- two `type: ignore` comments sit on the exact lines where `round(m, 1)` receives a possible `None` and a parameter has no annotation. Those are real findings.

She sends it back with firm rules: select `E F I B UP A`; no blanket ignores; no `type: ignore`; `checks.py` runs ruff check, ruff format `--check`, mypy and pytest, and must fail if any fails; show the original findings first. Then she proves `checks.py` can fail by pasting `import os` into a file and watching it go red.

The agent did the typing. The settings that made "all checks pass" mean something were hers.

## In your tool

These are command-line tools, so they are the same in every editor. Many editors also show findings as you type (ruff and mypy both have editor integrations; not checked here).

| | |
|---|---|
| Lint | `python -m ruff check src tests` (add `--fix` to apply safe fixes) |
| Format | `python -m ruff format src tests` (rewrite) or `python -m ruff format --check src tests` (report only) |
| Type check | `python -m mypy src` (settings from `[tool.mypy]`) |
| All at once | `python checks.py`, the script you write in the lab |

Checked on 2026-12-25 against the [ruff configuration](https://docs.astral.sh/ruff/configuration/), [ruff formatter](https://docs.astral.sh/ruff/formatter/) and [mypy configuration](https://mypy.readthedocs.io/en/stable/config_file.html) documentation (the `[tool.ruff]`, `[tool.ruff.lint]` `select`/`ignore`/`extend-select` and `[tool.mypy]` `strict` settings; the commands `ruff check`, `ruff format`, `ruff format --check`), and by running ruff 0.17.8 and mypy 2.5.0 on Windows. The rule list was not re-read in full; look codes up on the [ruff rules page](https://docs.astral.sh/ruff/rules/).

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| `flake8` + `black` + `isort` + `pylint`, each with its own config file | four tools, four configs, slow, they disagree | one `[tool.ruff]` for lint and format |
| `pyflakes`/`pycodestyle` run by hand | forgotten | one command that runs everything |
| `# type: ignore` / `# noqa` (bare) on the failing line | hides a real finding | fix it, or ignore one named rule with a reason |
| `select = ["ALL"]` then a long `ignore` list | the list becomes the real config, unreviewed | choose families on purpose |

## Common mistakes

- **Trusting "all checks pass" without reading the config.** What was turned off?
- **A check script that only reports.** It must exit non-zero on failure.
- **Running ruff on everything** (including scratch scripts and the lab's own `check.py`): scope it to `src` and `tests`.
- **Fixing by deleting code.** Removing an "unused" import that is actually re-exported (in `__init__.py`) breaks users.
- **Letting `--fix` run unread.** Look at the diff.

<details>
<summary>Optional deep dive: when is ignoring right?</summary>

Ignore a rule when it is **wrong for your code** and you can say why in one sentence: for example `E501` (line too long) in a file of long URLs, or `F401` in an `__init__.py` that deliberately re-exports names. Put the reason next to the ignore. A good test: could a new teammate tell *from the config alone* why this rule is off?
</details>

## Summary

- Linter, formatter and type checker catch different mistakes; none replaces tests or review.
- Configure ruff and mypy in `pyproject.toml`; choose rule families on purpose.
- Every finding gets a decision: fix, ignore with a narrow reason, or change the rule. Never a blanket silence.
- One command, non-zero on any failure, proven by planting a defect.

## Lab

[`lab/`](lab/README.md): a small package full of planted problems. You configure the tools, fix everything without silencing, write `checks.py`, and record a decision for every original finding. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Ruff: configuration](https://docs.astral.sh/ruff/configuration/) and [rules](https://docs.astral.sh/ruff/rules/) (official).
- [Ruff: the formatter](https://docs.astral.sh/ruff/formatter/) (official).
- [mypy: the configuration file](https://mypy.readthedocs.io/en/stable/config_file.html) and [command line](https://mypy.readthedocs.io/en/stable/command_line.html) (official).
- [`typing`: support for type hints](https://docs.python.org/3/library/typing.html) (Python documentation).

**See also:** [M06-03 Static checks](../../m06-harnesses-loops/03-static-checks/README.md) puts these tools in one command that an agent runs in a loop.

Previous: [M01-05 Testing with pytest](../05-testing-with-pytest/README.md) · Module: [M01](../README.md) · Next: [M01-07 Git and GitHub for projects](../07-git-and-github-for-projects/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
