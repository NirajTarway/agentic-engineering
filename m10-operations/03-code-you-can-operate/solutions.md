# Solutions: M10-03

A reference. Do yours first: other solutions pass too, and the documents must be your own. With these files the check prints `12/12 checks passed`.

## Reference `service.py`

````python
"""Averages and totals of shared expenses, with one event per request."""
import json
import time

RELEASE = "2.4.0"
GROUPS = {"trip": [3000, 1500, 600], "flat": [900], "empty": []}


def iso(seconds):
    """Given: a time as readable text."""
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(seconds))


def total(group):
    return sum(GROUPS[group])


def average(group):
    return total(group) / len(GROUPS[group])


ROUTES = {"/total": total, "/average": average}


def handle(request, log, clock=time.time):
    start, error = clock(), None
    route = request.get("route")
    if route not in ROUTES or request.get("group") not in GROUPS:  # expected: the caller asked for something we do not have
        status, body = 404, {"error": "not found"}
    else:
        try:
            compute = ROUTES[route]
            status, body = 200, {"value": compute(request["group"])}
        except Exception as e:  # unexpected: loud in the log, quiet to the user
            error = type(e).__name__
            status, body = 500, {"error": "internal error", "id": request.get("id")}
    # the fields are chosen one by one, so nothing personal can slip in
    log(json.dumps({"time": iso(start), "id": request.get("id"), "route": route, "status": status,
                    "ms": round((clock() - start) * 1000), "error": error, "release": RELEASE}))
    return status, body
````

## Reference `logtool.py`

````python
"""Answer three questions from a log: what is broken, since when, for whom. Read-only.

    python logtool.py summary FILE      python logtool.py by KEY FILE      python logtool.py first-error FILE
"""
import json
import math
import sys


def _events(lines):
    events, broken = [], 0
    for line in lines:
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except ValueError:
            event = None
        if isinstance(event, dict):
            events.append(event)
        else:
            broken += 1
    return events, broken


def _count(events):
    """Given: requests and errors of a list of events."""
    return {"requests": len(events), "errors": sum(e.get("status", 0) >= 500 for e in events)}


def by(lines, key):
    groups = {}
    for e in _events(lines)[0]:
        groups.setdefault(e.get(key), []).append(e)
    return {value: _count(events) for value, events in groups.items()}


def summary(lines):
    events, broken = _events(lines)
    routes = {}
    for e in events:
        routes.setdefault(e.get("route"), []).append(e)
    for route, group in routes.items():
        ms = sorted(e.get("ms", 0) for e in group)
        routes[route] = {**_count(group), "p95_ms": ms[math.ceil(95 * len(ms) / 100) - 1]}
    counts = _count(events)
    share = round(counts["errors"] / counts["requests"], 4) if events else 0.0
    return {**counts, "error_share": share, "broken_lines": broken, "routes": routes}


def first_error(lines):
    errors = [e for e in _events(lines)[0] if e.get("status", 0) >= 500]
    return min(errors, key=lambda e: e["time"], default=None)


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
````

## Reference `RUNBOOK.md`

````markdown
# Runbook: averages are missing

## Symptom
Users see "internal error" instead of an average, or support reports missing averages. The alert is called "errors on /average". Totals usually still work.

## Look first
Is it one route or everything?

```text
python logtool.py summary incident.log
```

If only `/average` has errors, go on. If all routes have them, the problem is bigger than this page: go to "Next person".

Did it start with a release?

```text
python logtool.py by release incident.log
python logtool.py first-error incident.log
```

Errors in one release only, and a first error shortly after it went live, mean that the release is the cause.

## Safe actions
If only the newest release has errors, roll back at once (see DEPLOY.md, "How to go back"). It helped if the errors by release stop growing within five minutes. Write the time into the incident channel.

## Ask first
Do not change data and do not edit code on the live system. Ask the maintainer on duty before you switch off the route for everybody.

## Next person
Call the maintainer of the service. Tell them the affected route, the release, the time of the first error and what you have already done, with one request id as an example.
````

## Exercise notes

1. Logs an e-mail address (privacy); no id, no status, no duration (nothing to count or find); `except Exception` returns 200 with an empty body (wrong answer, no trace); an unknown group and a real crash look the same; the release is missing. The original tests found none of them, because they asked only for good answers.
2. There is no right answer without the product owner: 0, "no expenses yet" or a 404 are all defensible. The point is that somebody decides it and writes it down.
3. Good criteria can fail: "an unexpected error leaves an event with its type" can be tested; "has good logging" cannot.
4. With the tool, the answers contain numbers you can check. With the raw file, look for invented counts: language models are bad at counting long lists. The log is also untrusted text ([M10-04](../04-an-agent-on-call/README.md)).
5. For example: at least 5 errors and at least 10% errors among the last 50 requests to `/average`. On this log it fires at 09:23:05, two minutes after the first error. Before 2.4.0 there are no errors, so there is no false alarm in this log. A real log has some noise, so test on more than one day.

**Challenge.** The most common answers are the release, the customer's plan or region (not the name), and the id that connects two services.

## Self-check answers

1. The user gets a wrong answer and nobody learns that something failed.
2. Time, id, route, status, duration, error type, release. Never personal data, contents or secrets.
3. Most incidents start with a change, and it shows which one.
4. Symptom, look first, safe actions, ask first, next person.
5. Somebody followed it, or a check runs its commands.
