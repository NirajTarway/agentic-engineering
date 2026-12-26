# Lab: rename a column while people use it

`apps.py` contains three versions of the same small app: version 1 knows `name`, version 2 writes both columns, version 3 knows only `display_name`. You and your agent write the steps in between (`migrate.py`) and a small flag helper (`flags.py`). The database lives in memory, so nothing on your computer is changed.

## Setup

Python 3.11 or newer; nothing to install (`requirements.txt` is empty on purpose). Work in your own copy of this folder.

```bash
python check.py
```

**What you should see:** the untouched starter ends with `0/12 checks passed`. That is intended.

## Steps

1. **You:** read `apps.py`. For each version write down which columns it reads and which it writes. What would happen to version 1 after a plain rename?
2. **You:** copy `PLAN.template.md` to `PLAN.md` and write the plan **before** any code exists: the steps in order, which versions run at each step, how to go back, and which step is final.
3. **Agent (you review):** implement `migrate.py`. `con` is an open SQLite connection.
   - `expand(con)`: add the empty text column `display_name`. Running it twice is fine.
   - `backfill(con, batch=100)`: copy `name` to `display_name` for at most `batch` rows where `display_name` is empty (`NULL`) and `name` is not; commit; return how many rows were copied.
   - `copy_problems(con)`: return `{"empty": [ids], "different": [ids]}`: rows without a `display_name`, and rows where both columns are filled and differ. Sorted by id.
   - `can_start_v3(con, live)`: `live` is the set of running versions, for example `{"v1", "v2"}`. True only if `v1` is not running and there are no problems.
   - `contract(con, live)`: drop the column `name`. Raise `RuntimeError` with a reason if `v1` or `v2` is running, or if a `display_name` is empty.
4. **Agent (you review):** implement `flags.py`. A flag is `{"percent", "until", "owner"}`.
   - `is_on(flags, name, user, today)`: `False` for an unknown flag or if `today` is after `until`; otherwise True for a stable share of users (SHA-256 of `"<name>:<user>"` modulo 100, below `percent`).
   - `expired(flags, today)`: the sorted `(name, owner)` pairs of flags whose end date has passed.
5. **You:** review. Does any step touch all rows at once? Is there a step that a second run would break? Could `contract` run by accident?
6. **You:** compare the code with your plan, correct whichever is wrong, and run `python check.py`.

   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ expand ... twice is fine | look at `PRAGMA table_info(customers)` first |
| ✘ backfill works in batches | choose the ids with `LIMIT` in an inner query, and return the number of changed rows |
| ✘ a late write by version 1 is found | compare the two columns; do not trust that the backfill did everything |
| ✘ contract refuses ... | raise `RuntimeError` **before** the column is dropped |
| ✘ PLAN.md ... | the final step must be named (`contract`), with a person's approval |

## Honest limits

One connection, 250 rows, no real traffic. The lab shows the order and the checks. It does not show locks, timeouts or replicas; test the same steps on a copy of your real database with its real size.
