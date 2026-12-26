"""Scorecard for this lab. Run from the lab folder: python check.py   (standard library only)"""
import importlib, json, pathlib, re, subprocess, sys, tempfile

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    why = ""
    try:
        ok = bool(fn())
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok, why = False, f" [{type(e).__name__}: {str(e)[:120]}]"
    RESULTS.append(ok)
    print(("✔ " if ok else "✘ ") + name + ("" if ok else f"\n    hint: {hint}{why}"))


def raises(kind, fn):
    try:
        fn()
    except kind as e:
        return str(e) or True
    return False


def doc(name):
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def section(text, title):
    m = re.search(rf"^##[ \t]+{re.escape(title)}[ \t]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def filled(text, titles, words=12):
    """Every section exists, has enough words and no leftover hint."""
    return "(write here" not in text and all(len(re.findall(r"\w+", section(text, t))) >= words for t in titles)


import shlex
S, L = importlib.import_module("service"), importlib.import_module("logtool")


def ask(route="/total", group="trip", **more):
    lines, ticks = [], iter([1000.0, 1000.25, 1000.5, 1000.75, 1001.0])
    answer = S.handle({"id": "r7", "route": route, "group": group, "email": "ana@mail.example", **more}, lines.append, clock=lambda: next(ticks))
    return answer, lines


check("good requests still work", lambda: ask()[0] == (200, {"value": 5100}) and ask("/average", "flat")[0] == (200, {"value": 900.0}), "do not change total and average")
check("an unknown route or group is a 404, not an empty success", lambda: ask(group="nope")[0] == ask(route="/nope")[0] == (404, {"error": "not found"}), "expected errors get their own status")
check("an unexpected error is a 500 with the request id and no details", lambda: ask("/average", "empty")[0] == (500, {"error": "internal error", "id": "r7"}), "the average of an empty group divides by zero")


def _event():
    e = [json.loads(x) for x in ask("/average", "empty")[1]]
    return e == [{"time": "1970-01-01T00:16:40Z", "id": "r7", "route": "/average", "status": 500, "ms": 250, "error": "ZeroDivisionError", "release": "2.4.0"}]
check("the event has time, id, route, status, ms, error type and release", _event, "ms: end minus start, using clock(); time: iso(start)")
check("exactly one event per request, whatever happens", lambda: all(len(ask(r, g)[1]) == 1 and json.loads(ask(r, g)[1][0])["status"] == s for r, g, s in (("/total", "trip", 200), ("/total", "nope", 404), ("/x", "trip", 404), ("/average", "empty", 500))), "one place that logs, at the end")
check("no personal data in the log", lambda: not re.search(r"ana@|mail\.example|trip|secret", "".join(ask(note="secret")[1] + ask("/average", "empty", note="secret")[1])), "log chosen fields, never the request")
LINES = (ROOT / "incident.log").read_text(encoding="utf-8").splitlines()
W = [json.dumps({"time": f"2026-01-01T00:00:{i:02}Z", "route": "/a", "status": 500 if i in (7, 3) else 200, "ms": i, "release": "1"}) for i in range(20, 0, -1)]


def _summary():
    s = L.summary(LINES)
    return (s["requests"], s["errors"], s["error_share"]) == (400, 24, 0.06) and s["routes"]["/average"]["errors"] == 24 and s["routes"]["/total"]["errors"] == 0 and L.summary(W)["routes"] == {"/a": {"requests": 20, "errors": 2, "p95_ms": 19}}
check("summary: 400 requests, 24 errors, all on one route; p95 by nearest rank", _summary, "20 values: position ceil(19.0) = 19")
check("a broken line is counted and does not stop the tool", lambda: L.summary(LINES)["broken_lines"] == 1 and L.summary(["{", "[1]", "7", "", W[0]])["broken_lines"] == 3 and L.summary([])["error_share"] == 0.0, "'[1]' is JSON, but not an event; an empty line is nothing")
check("by: the errors belong to one release", lambda: L.by(LINES, "release") == {"2.3.1": {"requests": 240, "errors": 0}, "2.4.0": {"requests": 160, "errors": 24}}, "group by any key")
check("first_error finds the earliest, not the first in the file", lambda: json.loads(W[-3])["status"] == 500 and L.first_error(W)["time"].endswith(":03Z") and L.first_error(LINES)["release"] == "2.4.0" and L.first_error([W[0]]) is None, "compare the time field")
RB = doc("RUNBOOK.md")
CMDS = [c.strip() for block in re.findall(r"```\w*\n(.*?)```", RB, re.S) for c in block.splitlines() if c.strip().startswith("python logtool.py ")]


def _run():
    for c in CMDS:
        r = subprocess.run([sys.executable, "logtool.py", *shlex.split(c)[2:]], cwd=ROOT, capture_output=True, text=True, timeout=60)
        if r.returncode != 0 or not r.stdout.strip():
            raise RuntimeError(f"this command fails: {c}")
    return len(set(CMDS)) >= 3
check("every command in the runbook works, and there are at least three", _run, "put them in fenced code blocks, one per line")
check("RUNBOOK.md: five sections", lambda: filled(RB, ["Symptom", "Look first", "Safe actions", "Ask first", "Next person"]), "copy RUNBOOK.template.md and replace every hint")

passed = sum(RESULTS)
print(f"\n{passed}/{len(RESULTS)} checks passed")
sys.exit(0 if passed == len(RESULTS) else 1)
