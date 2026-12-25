# Lab: make the agent's ledger modern and true

`src/ledgerlab/ledger.py` is what an agent might write when asked for "a ledger module": it works, but it is half-typed and old-style. `tests/test_ledger.py` describes the **modern** API you must reach (a frozen dataclass `Entry`, an Enum `Kind`, paths as `Path`). The tests are the spec: do not edit them.

## Setup

```bash
uv venv
uv pip install -r requirements.txt
# fallback: python -m venv .venv ; activate it ; pip install -r requirements.txt
```

Run tools through the environment's Python (`.venv/bin/python`, on Windows `.venv\Scripts\python`) or after activating it.

**What you should see now:** `python -m pytest -q` fails at once with `ImportError: cannot import name 'Entry'` (the starter has no `Entry`). `python -m mypy -p ledgerlab` reports `Found 7 errors in 1 file`. Both red starts are on purpose.

## Steps

1. **You:** read `ledger.py` and `tests/test_ledger.py`. List, in `NOTES.md` or on paper, what the tests demand that the code does not do yet.
2. **Agent (optional):** give the agent `ledger.py`, the tests and these rules: *modern type syntax; frozen dataclass `Entry`; Enum `Kind`; `Path`; `logging` not `print`; f-strings; no `Any`, no `cast`, no `type: ignore`; run `python -m mypy -p ledgerlab` and `python -m pytest -q` and show me the output.* No agent? Write it yourself: it is about 60 lines.
3. **You: review before running.** For every function ask: Is each hint **true**? Is any hint **too loose**? Is there an `Any`? What happens for an empty list, a missing name, an unknown kind?
4. **You:** run `python -m pytest -q` (**what you should see:** `8 passed`) and `python -m mypy -p ledgerlab` (**what you should see:** `Success: no issues found in 2 source files`).
5. **You:** copy `TYPES.template.md` to `TYPES.md` and answer its three questions in your own words.
6. **You:** run `python check.py`.

**What you should see:** `17/17 checks passed`. Before you start it shows `1/17`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| all tests pass | read the first failure; an Enum value or a frozen field is usually the cause |
| mypy --strict finds no problems | read the line it prints: each message names a file and line |
| every function has all annotations | a helper or a lambda-assigned function, a missing `-> None`, or an unannotated parameter |
| no escape hatches | `Any`, `cast` or `# type: ignore` is present: remove it and fix the cause |
| total is declared to return int | the hint still says `float` |
| TYPES.md | an answer is under 15 words, or does not say what would go wrong |
