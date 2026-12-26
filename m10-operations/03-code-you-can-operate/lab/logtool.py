"""Answer three questions from a log: what is broken, since when, for whom. Read-only.

    python logtool.py summary FILE      python logtool.py by KEY FILE      python logtool.py first-error FILE
"""
import json
import math
import sys


def _events(lines):
    raise NotImplementedError("(events, number of broken lines); an event is a JSON object")


def _count(events):
    """Given: requests and errors of a list of events."""
    return {"requests": len(events), "errors": sum(e.get("status", 0) >= 500 for e in events)}


def by(lines, key):
    raise NotImplementedError("value of key -> requests and errors")


def summary(lines):
    raise NotImplementedError("requests, errors, error_share, broken_lines and routes with p95_ms")


def first_error(lines):
    raise NotImplementedError("the error event with the earliest time, or None")


def main(args):
    if len(args) == 2 and args[0] in ("summary", "first-error") or len(args) == 3 and args[0] == "by":
        with open(args[-1], encoding="utf-8") as f:
            lines = f.readlines()
        result = summary(lines) if args[0] == "summary" else first_error(lines) if args[0] == "first-error" else by(lines, args[1])
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
