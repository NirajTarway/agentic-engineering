# Solutions: M10-05

A reference. Do yours first: other solutions pass too, and the documents must be your own. With these files the check prints `10/10 checks passed`.

## Reference `sample_repo/AGENTS.md`

````markdown
# Instructions for agents

- Run the tests with `python -m pytest tests/test_split.py`.
- Format the code with `ruff format` before every commit (settings in `pyproject.toml`).
- The money rules and the style guide are in `docs/money.md`. Read them before you change `src/split.py`.
- Never edit `docs/money.md` without asking.
````

## Reference `upkeep.py`

````python
"""Sort updates, find stale instructions, show what is due.

    python upkeep.py updates      python upkeep.py stale FOLDER      python upkeep.py due
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ENDINGS = (".py", ".md", ".toml", ".json", ".yml", ".sh")


def kind_of_update(current, new):
    if not all(re.fullmatch(r"\d+\.\d+\.\d+", v) for v in (current, new)):
        raise ValueError(f"not a plain version: {current} or {new}")
    a, b = ([int(x) for x in v.split(".")] for v in (current, new))
    if b <= a:
        raise ValueError(f"{new} is not higher than {current}")
    if a[0] != b[0] or (a[0] == 0 and a[1] != b[1]):  # below 1.0.0 a new minor version may break everything
        return "major"
    return "minor" if a[1] != b[1] else "patch"


def decide(update):
    kind = kind_of_update(update["current"], update["new"])
    if kind == "major":
        return "plan", "may break us: write a task card" + (", soon: it fixes a vulnerability" if update["security"] else "")
    if update["age_days"] < 7 and not update["security"]:
        return "wait", "very new: a bad version is often found within days"
    if update["tests"] != "green":
        return "review", "the tests are not green"
    if kind == "minor":
        return "review", "new behaviour: read the change notes"
    return "merge", "security fix, tests green" if update["security"] else "patch, tests green"


def stale_references(text, folder):
    stale = set()
    for quoted in re.findall(r"`([^`\n]+)`", text):
        for part in quoted.split():
            looks_like_path = "/" in part or part.endswith(ENDINGS)
            if looks_like_path and not part.startswith(("-", "http")) and not (Path(folder) / part).exists():
                stale.add(part)
    return sorted(stale)


def read_calendar(text):
    """Given: the rows of the calendar table in MAINTENANCE.md."""
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and len(cells) == 5 and cells[1].isdecimal():
            last = None if cells[4].lower() == "never" else date.fromisoformat(cells[4])
            rows.append({"task": cells[0], "every": int(cells[1]), "owner": cells[2], "evidence": cells[3], "last": last})
    return rows


def due(rows, today):
    late = []
    for r in rows:
        days = float("inf") if r["last"] is None else (today - r["last"]).days - r["every"]
        if days >= 0:
            late.append((-days, r["task"]))
    return [task for _, task in sorted(late)]


def main(args):
    if args == ["updates"]:
        for u in json.loads(Path("updates.json").read_text(encoding="utf-8")):
            verdict, reason = decide(u)
            print(f"{verdict:<7} {u['name']:<13} {u['current']} -> {u['new']:<7} {reason}")
    elif len(args) == 2 and args[0] == "stale":
        found = stale_references((Path(args[1]) / "AGENTS.md").read_text(encoding="utf-8"), args[1])
        print("\n".join(found) or "every path in AGENTS.md exists")
    elif args == ["due"]:
        print("\n".join(due(read_calendar(Path("MAINTENANCE.md").read_text(encoding="utf-8")), date.today())) or "nothing is due")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

## Reference `MAINTENANCE.md`

````markdown
# Maintenance plan

## Calendar

| Task | Every (days) | Owner | Evidence | Last done |
|---|---|---|---|---|
| Sort and handle library updates | 7 | maintainer on duty | merged or planned update list | 2026-12-21 |
| Check instruction files for stale paths | 30 | tech lead | output of `upkeep.py stale` in the log | 2026-12-01 |
| Run the small agent benchmark | 90 | tech lead | dated table of results | never |
| Practise a rollback | 90 | maintainer on duty | time it took, written in DEPLOY.md | 2026-10-15 |
| Restore a backup on a test machine | 180 | operations | restored file and the date | never |
| Remove expired flags and skipped tests | 30 | product owner | the commit that removes them | 2026-12-10 |

## Update policy
Patch versions with green tests merge without a person, except in the payment code. Minor versions are reviewed by the maintainer on duty, major ones get a task card. Security fixes are handled on the same day. Only the tech lead makes exceptions and writes the reason into the pull request.

## The agent's setup
Every month we check that all paths and commands in the instruction file exist, and delete rules that no longer change anything. After a change of model we run the benchmark again before we trust the old settings, and we review the permission list.

## What we stopped maintaining
We removed the export to the old spreadsheet format. Three users still had it; we told them two months before and accept that one of them now converts files by hand.
````

## Exercise notes

1. Expect surprises: many projects have more red tests and missing change notes than major versions. "I do not know the change notes" is a reason for review.
2. Wrong alarms are typical for examples such as `path/to/file` and for files that are created later. Decide whether to change the text or to teach the tool an exception, and prefer changing the text.
3. Use `importlib.util.find_spec(name)`; it returns `None` if the module is missing. Run it in the project's own environment, or everything looks missing.
4. A good result has a small diff, untouched tests and an honest list of unverified points. If the agent claims that everything is verified, ask which test covers each changed call.
5. Many projects move faster than a policy like this one. Look at the cases where a patch version broke something: they show which tests are missing.

**Challenge.** Git keeps what you delete, so the way back is a commit id. The hard part is asking the people who might still use it.

## Self-check answers

1. Below 1.0.0 a new minor version may break its users.
2. Harmful or broken versions are often found within days. Not when it is a security fix.
3. The tests are the proof that the update is safe; changing them removes the proof.
4. Paths, commands, rules, skills, permissions, and advice made for an older model.
5. An interval, an owner and evidence.
