# Lab: tests that can fail

`src/tallysplit/splitter.py` splits an amount of cents between people by shares. Its spec is in the docstring. `tests/test_basic.py` has one test. `mutants/` has five broken copies of `splitter.py`. You write the tests; the check script runs them against the real code (must pass) and against every mutant (must fail).

**You may not change `src/`.** You test the code; you do not fix it.

## Setup

```bash
uv venv
uv pip install -r requirements.txt
# fallback: python -m venv .venv ; activate ; pip install -r requirements.txt
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pytest -q
```

**What you should see:** `1 passed`. One passing test is not a safety net: `python check.py` shows `2/16`.

## Steps

1. **You:** read the spec in the docstring of `split_by_shares` and `src/tallysplit/cli.py`. List, on paper, every promise the docstring makes (the parts add up; ties go to...; zero shares...; errors...). Each promise needs a test.
2. **You:** read the five mutant files (`mutants/m1_...py` and so on; the first line says what was broken). For each, guess which kind of test would catch it.
3. **Agent (optional):** ask for tests: give it the module, the spec and the rule "fixed expected values, no copy of the implementation's formula; parametrize tables; pytest.raises for bad input; a huge-amount case; CLI tests with tmp_path and capsys; show me the output of `python -m pytest -q`". **You: do not run `check.py` yet.**
4. **You: press the test button.** Run `python check.py` and read which mutants survive. For each survivor, find the missing test, write it yourself, and run again. (If an agent wrote your tests, notice what it missed.)
5. **You: review every test.** For each one ask: if the code were wrong, would this fail? Does it check a fixed expected value? Delete or fix any test that only repeats the code's own arithmetic.
6. **You:** copy `TEST_NOTES.template.md` to `TEST_NOTES.md` and fill the three sections.
7. **You:** run `python check.py`.

**What you should see:** `16/16 checks passed`. Your own test count will differ; the check needs at least 12.

## If the check fails

| ✘ | Likely cause |
|---|---|
| the code under test is unchanged | you edited `src/`; restore it |
| your tests pass on the real code | a test of yours expects something the spec does not say; fix the test |
| your tests use ... | the check looks for `parametrize`, a fixture, `pytest.raises` and a test with a `tmp_path` parameter |
| your tests catch mutant mN | open `mutants/mN_...py`; see what changed; write a test that fails *only* because of that change |
| TEST_NOTES.md | a section is under its word count, or the first does not name a mutant such as `m3` |
