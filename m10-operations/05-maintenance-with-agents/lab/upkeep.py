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
    raise NotImplementedError("'patch', 'minor' or 'major'; ValueError for other forms and for versions that are not higher")


def decide(update):
    raise NotImplementedError("(verdict, reason): plan, wait, review or merge, checked in this order")


def stale_references(text, folder):
    raise NotImplementedError("sorted paths in single backticks that do not exist under folder")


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
    raise NotImplementedError("names of due, late and never-done tasks: never done first, then the latest")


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
