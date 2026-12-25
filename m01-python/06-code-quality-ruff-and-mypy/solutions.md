# Solutions: M01-06

## The expected end state

`pyproject.toml` gains:

```toml
[tool.ruff]
line-length = 88
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "A"]

[tool.mypy]
strict = true
```

`stats.py` after the fixes: imports removed (`F401`), no `typing` imports (`UP035`), `list[int]` and `float | None` (`UP006`, `UP045`), `seen: list[int] | None = None` with `skip = seen or []` inside (`B006`, and mypy's missing annotation), parameters `number` and `kind` instead of `id` and `type` (`A002`), an f-string (`UP032`), double-quoted dict (formatter). `report.py`: `shown = "none" if m is None else str(round(m, 1))` (mypy's `round` of a possible `None`). `checks.py` runs the four commands and exits 1 if any fails.

Tested: this end state passes `python check.py` 14/14, including the planted-`import os` test of `checks.py`. The starter shows `4/14`. With ruff 0.17.8 the original findings, with the six families selected, were: `F401` (2), `I001`, `UP035`, `UP006` (3), `UP045`, `B006`, `A002` (2) and `UP032`. mypy reported 2 errors (a missing annotation, and `round()` of `float | None`). Code names and counts can change with your ruff version; the *kinds* of finding will not.

## Reference `DECISIONS.md`

```markdown
## Findings and decisions
- F401 unused import (sys and os): fix, delete both; nothing used them.
- I001 unsorted imports: fix with the formatter-compatible order, standard library first and alphabetical.
- B006 mutable default argument (seen=[]): fix, use None and create the list inside, because the shared list would remember values between calls.
- A002 parameters named id and type shadow builtins: fix, renamed to number and kind, callers updated.
- UP006, UP035 and UP045 old typing names (List, Optional): fix, use list[int] and float | None; UP032 str.format: fix, an f-string.
- Format findings: fix, run ruff format. mypy: the missing annotation on seen and the round() of a possible None: fix both, handling None explicitly.

## One thing these tools cannot catch
A function that computes the wrong thing, for example the mean divided by the wrong count, still passes ruff and mypy; only a test with a known answer would notice it.
```

## Exercise answers

1. The unused variable: ruff (`F841`); the badly spaced line: only `ruff format --check` (a linter with the `E` family may also flag some spacing, but formatting is the formatter's job); `return "x"` from `-> int`: only mypy. A test would catch none of the first two and the third only if it ran that path. That is the point of the table: three tools, three different nets.
2. `ALL` produces hundreds of findings, many of them contradicting each other (two docstring styles) or being about taste. A team cannot meaningfully agree with a list that long, so the real configuration becomes the huge `ignore` list nobody reviewed. Choose families on purpose.
3. Safe: removing an unused import, converting `.format` to an f-string. Read twice: removing an "unused" import that is a re-export (in an `__init__.py`), or an unsafe fix that changes behaviour.
4. Look for: `select = ["ALL"]` plus a long `ignore`; `per-file-ignores` that switch off whole directories; `--ignore-missing-imports` everywhere; a script that runs only some tools; `|| true` at the end of a command (it swallows the failure). Each is a way for "all checks pass" to be a lie.
5. Any answer with evidence counts. Typical: `C4` (simplify comprehensions) is low-noise and worth keeping; `PT` helps pytest style; `S` (security) produces false positives on test code, so enable it for `src` only with a per-file ignore for tests.

## Self-check

1. The linter finds probable bugs and bad patterns (unused imports, mutable defaults); the formatter fixes layout; the type checker finds contradictions between hints and values.
2. Defaults differ between versions, and what you rely on silently can change; choosing families makes the rule set part of the project.
3. Fix it; ignore one named rule narrowly with a reason; change the rule with a recorded reason. Dishonest: a blanket silence (`ALL`, a whole family, `# type: ignore` to make red go away).
4. Otherwise a failing check is invisible (in CI or to an agent). Prove it by planting a defect and watching it fail.
5. Because the setup may have switched the rules off; read the configuration and the script, and plant a defect.
