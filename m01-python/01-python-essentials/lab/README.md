# Lab: ten functions and three tracebacks

You write ten small functions (`src/essentials.py`), explain each in your own words (`ESSENTIALS.md`), and read three crashes (`TRACEBACKS.md`). Everything runs with plain Python and pytest. **No agent is required**; where one helps, the step says so.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

(M01-02 replaces these commands with uv and explains what they do. For now, copy them.)

**What you should see:** `32 failed` (every function raises `NotImplementedError`). That red start is on purpose.

## Steps

1. **You:** open `src/essentials.py`. Read the docstring of each function: it is the spec. Then read `tests/test_essentials.py`: it is the proof. Do not edit the tests.
2. **You:** write `clean_names`, `word_counts`, `parse_amount`, `format_cents` **by hand**. Run `pytest -q -k clean_names` (and so on) after each. *Why by hand:* you keep the skill you are practising (see M08-05).
3. **Agent (optional):** for `Ledger`, `chunk`, `safe_int`, `read_lines`, `group_by`, `add_tag`, either write them yourself or give the agent the docstring and the tests and ask it for an implementation. **You:** read what comes back with the checklist below *before* you run the tests.
   - Is any default argument a list, dict or set?
   - Is any `float` used for money?
   - Is there a bare `except:`?
   - Is every file opened in a `with` block (or read with `read_text`)?
   - Could any input make it crash with a different error than the spec says?
4. **You:** run `pytest -q`. **What you should see:** `32 passed`.
5. **You:** copy `ESSENTIALS.template.md` to `ESSENTIALS.md`. For each function write 20 or more words: what it does, *why it works* (name the Python feature) and one mistake it avoids. Sentences, not code. If you cannot explain a function, you do not own it: ask the agent to explain it, then close the answer and write it yourself.
6. **You:** run each script in `broken/` (`python broken/a_keyerror.py` and so on). Read each traceback **from the bottom up**. Copy `TRACEBACKS.template.md` to `TRACEBACKS.md` and fill one row per script.
7. **You:** run `python check.py`.

**What you should see:** `16/16 checks passed`. Before you start, the same command shows `4/16`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| all tests pass | read the first failing test: it shows the input and what was expected |
| chunk is a generator | you built and returned a list; use `yield` |
| add_tag has no mutable default | the default is `[]`; use `None` |
| ESSENTIALS.md: every function explained | a section is missing, still says `(write here)`, or has under 20 words |
| ESSENTIALS.md: your own words | you pasted code, or a long line of code appears inside the text |
| TRACEBACKS.md row | the *line* is the last line inside that script's own file; the *root cause* is the first exception printed |
