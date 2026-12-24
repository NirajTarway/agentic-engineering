# Reference solution: CSV import

One complete worked example of the capstone with the **CSV import** feature. **Do your own spec first**, then compare.

## What is here

- `final/`: every deliverable in its final form: `SPEC.md`, `TASKS.md`, `AGENTS.md`, `REVIEW.md`, `PULL_REQUEST.md`, `REPORT.md`, the code (`src/tally/importer.py`, `src/tally/cli.py`) and the tests (`tests/test_import.py`, `tests/test_import_cli.py`).
- `build_history.py`: builds a real git repository (in `work/ref`, ignored by git) from the starter and `final/`, committed in the order a disciplined engineer would: spec, tasks, then tests before code for each task, review, report. The commit messages name the task.

## Run it

```bash
python build_history.py ../work-ref-copy   # any new folder name
cd ../work-ref-copy
python -m venv .venv
# activate it, then:
pip install -r requirements.txt
python check.py
```

**What you should see:** nine commits (a baseline and eight task commits), `python -m pytest -q` ending with `43 passed` (19 starter tests and 24 new), and `check.py` ending with `21/21 checks passed`.

## Honest notes

- **The review and the report here are illustrative.** The events (what the agent got wrong, the minutes spent) were composed to show the expected level of detail; they are not measurements. Your own must be true.
- The reference passes the automatic check; the rubric score in its report (84 of 100) is a self-assessment written for the example, not something `check.py` computed.
