# Lab: make a polite failure visible

`service.py` was "written by an agent". Its tests were green, and it cannot be operated: it hides errors, logs an e-mail address and gives you nothing to count. You make it operable, write a small log tool, and use both in a runbook that the check really runs. `incident.log` is a made-up log of 401 lines.

## Setup

Python 3.11 or newer; nothing to install (`requirements.txt` is empty on purpose). Work in your own copy of this folder.

```bash
python check.py
```

**What you should see:** the untouched starter ends with `1/12 checks passed`. That is intended.

## Steps

1. **You:** review `service.py` first and write down every problem you see. Then call it: `python -c "import service; print(service.handle({'id': 'r1', 'route': '/average', 'group': 'empty', 'email': 'ana@mail.example'}, print))"`. What does the user see, and what do you see?
2. **You:** write three acceptance criteria for operability, one sentence each, before you delegate anything. Compare them with step 3.
3. **Agent (you review):** change `handle(request, log, clock=time.time)` in `service.py`. `log` is a function that takes one line of text. Keep `total` and `average` as they are.
   - Return `(status, body)`: 200 with `{"value": ...}`; 404 with `{"error": "not found"}` for an unknown route or group; 500 with `{"error": "internal error", "id": <request id>}` for anything unexpected.
   - Call `log` **exactly once** per request, with one line of JSON: `time` (use the given `iso`, with the start time), `id`, `route`, `status`, `ms` (whole milliseconds from the start to the end, using `clock`), `error` (the type of an unexpected error, else `null`) and `release`.
   - Nothing else from the request may appear in the log: no e-mail address, no group name.
4. **Agent (you review):** implement `logtool.py`; the command line is given. All functions take a list of lines. Lines that are not a JSON object are counted, never fatal. An error is a status of 500 or more.
   - `summary(lines)`: `{"requests", "errors", "error_share", "broken_lines", "routes"}`; `error_share` has 4 decimals and is `0.0` without requests; `routes` maps each route to `{"requests", "errors", "p95_ms"}` (nearest rank: position `ceil(95 * n / 100)`).
   - `by(lines, key)`: for each value of `key` (for example `release`), `{"requests", "errors"}`.
   - `first_error(lines)`: the event with the earliest `time` among the errors, or `None`.
5. **You:** find out what happened in `incident.log`:

   ```text
   python logtool.py summary incident.log
   python logtool.py by release incident.log
   python logtool.py first-error incident.log
   ```

   Write down in one sentence: what is broken, since when, for whom.
6. **You:** copy `RUNBOOK.template.md` to `RUNBOOK.md` and write the page for "averages are missing". Put at least three `logtool.py` commands into fenced code blocks. `check.py` runs them (only commands that start with `python logtool.py`).
7. **You:** `python check.py`. Then give the runbook to somebody else, or read it again tomorrow.

   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ an unexpected error is a 500 ... | `except Exception` must set the status and the error type, not return a harmless answer |
| ✘ exactly one event per request | build the event in one place at the end, also for 404 and 500 |
| ✘ no personal data | choose the fields to log one by one; never log the request |
| ✘ a broken line is counted | catch `ValueError` from `json.loads`, and also handle lines that are valid JSON but not an object |
| ✘ every command in the runbook works | copy the failed command into your terminal |

## Honest limits

One small service and one invented log with a very clear cause. Real incidents often have several causes and gaps in the logs. The check can prove that your runbook's commands run; whether the page helps a tired person, only a person can tell you.
