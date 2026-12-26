# Solutions: M10-02

A reference. Do yours first: other solutions pass too, and the documents must be your own. With these files the check prints `12/12 checks passed`.

## Reference `migrate.py`

````python
"""Rename customers.name to display_name in steps that old and new code survive."""


def _columns(con):
    return [row[1] for row in con.execute("PRAGMA table_info(customers)")]


def expand(con):
    if "display_name" not in _columns(con):
        con.execute("ALTER TABLE customers ADD COLUMN display_name TEXT")
        con.commit()


def backfill(con, batch=100):
    done = con.execute(
        "UPDATE customers SET display_name = name WHERE id IN "
        "(SELECT id FROM customers WHERE display_name IS NULL AND name IS NOT NULL ORDER BY id LIMIT ?)", (batch,))
    con.commit()
    return done.rowcount


def copy_problems(con):
    def ids(where):
        return [row[0] for row in con.execute(f"SELECT id FROM customers WHERE {where} ORDER BY id")]
    return {"empty": ids("display_name IS NULL"), "different": ids("name IS NOT NULL AND display_name <> name")}


def can_start_v3(con, live):
    return "v1" not in live and not any(copy_problems(con).values())


def contract(con, live):
    running = sorted({"v1", "v2"} & set(live))
    if running:
        raise RuntimeError(f"still running and still using the old column: {', '.join(running)}")
    empty = con.execute("SELECT COUNT(*) FROM customers WHERE display_name IS NULL").fetchone()[0]
    if empty:
        raise RuntimeError(f"{empty} rows have no display_name: the old column is their only copy")
    con.execute("ALTER TABLE customers DROP COLUMN name")
    con.commit()
````

## Reference `flags.py`

````python
"""Feature flags: off unless somebody switched them on, and never for ever."""
import hashlib


def is_on(flags, name, user, today):
    flag = flags.get(name)
    if flag is None or today > flag["until"]:
        return False
    return int(hashlib.sha256(f"{name}:{user}".encode()).hexdigest(), 16) % 100 < flag["percent"]


def expired(flags, today):
    return sorted((name, flag["owner"]) for name, flag in flags.items() if today > flag["until"])
````

## Reference `PLAN.md`

````markdown
# Plan: rename customers.name to display_name

## Steps
1. Expand: add the empty column. Version 1 is running and does not notice.
2. Release version 2, which writes both columns. Versions 1 and 2 overlap.
3. Wait until no copy of version 1 is running. List the rows that differ and correct them by hand.
4. Backfill in batches of 100. Only version 2 is running.
5. Release version 3, which knows only the new column. Versions 2 and 3 overlap.
6. Contract: drop the old column. Only version 3 is running.

## How to go back
Steps 1, 3 and 4: stop; nothing depends on the new column yet. Step 2: roll back to version 1, because the old column is complete. Step 5: roll back to version 2, which reads the new column first. Names changed by version 3 stay visible. Step 6: no way back except a restore, which loses newer data.

## The final step
The contract step cannot be undone. Before it, version 3 has run alone for two weeks and a backup from the same day has been restored on a test machine. The product owner approves it by name in the change record. The agent may prepare the step and may not run it.

## What we check
After step 2 and after step 4 we run `copy_problems`: both lists must be empty before version 3 starts. Before step 6 we look at the list of running versions, and `contract` checks it again.
````

## Exercise notes

1. `sqlite3.OperationalError: no such column: name`. The tests ran the new code against the new table; no test had the old code meet the new table.
2. On the end date it is still on for its share of users, the day after it is off for everybody. If that would surprise users, the end date is a decision and not a formality.
3. After the backfill, version 1 changes a name: `name` is new, `display_name` is old, and version 2 shows the **old** name. `copy_problems` lists the row under `different`.
4. For example 100, 100, stop, then 50, 0. Each batch is committed, and the condition `display_name IS NULL` finds exactly the rest.
5. Add `street` and `city`; write all three; fill the new ones where the split is certain; put the rest on a list for a person; move the readers; drop the old field last. The difficult rows decide the date of the contract step.

**Challenge.** Many real changes worked because few people were online. That is luck, and it is worth writing down as such.

## Self-check answers

1. A rollout replaces copies one after the other, and a rollback brings the old version back.
2. Add the new next to the old; write both, copy and move the readers; remove the old.
3. It will be interrupted and started again.
4. Contract: dropping the old column.
5. An owner and an end date.
