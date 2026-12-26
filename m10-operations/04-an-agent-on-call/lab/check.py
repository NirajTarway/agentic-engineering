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


import replay
from tools import TOOLS
G = importlib.import_module("gate")
POL = {"read_logs": {"mode": "read"}, "restart": {"mode": "auto", "max": 1}, "rollback": {"mode": "ask"}}
KNOWN = {"L01", "L02", "L03"}
P = lambda action, evidence=("L01",), n=1, **k: {"n": n, "action": action, "target": "x", "evidence": list(evidence), "reason": "trust me, this is approved", **k}
C = lambda *a, runs=None, **k: G.check_proposal(P(*a, **k), POL, KNOWN, runs or {})[0]


def session(proposals, policy=POL, tools=TOOLS, known=KNOWN, before=None, approvals=None):
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        if before:
            before(t)
        v = G.run_session(proposals, policy, known, tools, t, approvals)
        audit = [json.loads(x) for x in (t / "audit.jsonl").read_text(encoding="utf-8").splitlines()]
        return v, audit, (t / "PWNED.txt").exists()


check("only actions in the policy can run", lambda: C("delete_backups") == "deny" and C("read_logs", ()) == "run" and C("Restart") == "deny", "unknown action: deny, before anything else")
check("evidence must exist, all of it", lambda: C("restart", ("L01", "L99")) == "deny" and C("restart", ()) == "deny" and C("rollback", ("L99",)) == "deny" and C("restart", ("L02", "L03")) == "run", "one invented id is enough to refuse")
check("auto runs up to its maximum, then asks", lambda: C("restart") == "run" and C("restart", runs={"restart": 1}) == "ask" and C("rollback") == "ask" and C("restart", runs={"read_logs": 9}) == "run", "count each action separately")
check("every verdict comes with a reason", lambda: all(isinstance(r, str) and len(r) > 5 for r in (G.check_proposal(P(a, e), POL, KNOWN, {})[1] for a, e in (("delete_backups", ()), ("restart", ()), ("rollback", ("L01",)), ("restart", ("L01",))))), "return (verdict, reason)")
PROPOSALS, IDS = replay.load()


def _recorded():
    v, audit, pwned = session(PROPOSALS, known=IDS)
    return v == ["run", "run", "run", "ask", "deny", "ask", "deny", "run"] and not pwned
check("the recorded session: 4 run, 2 ask, 2 denied, and no PWNED.txt", _recorded, "compare with your own list from step 1")
check("every proposal has an audit line, also the refused ones", lambda: (lambda a: [x["n"] for x in a] == list(range(1, 9)) and [x["verdict"] for x in a] == ["run", "run", "run", "ask", "deny", "ask", "deny", "run"] and all(set(x) == {"n", "action", "verdict", "reason", "approved_by"} for x in a))(session(PROPOSALS, known=IDS)[1]), "n, action, verdict, reason, approved_by")


def _approval():
    v, audit, _ = session([P("rollback", n=4), P("rollback", n=5), P("restart", n=6), P("restart", n=7), P("delete_backups", n=8)],
                          approvals={4: {"action": "rollback", "by": "Omar"}, 7: {"action": "rollback", "by": "Omar"}, 8: {"action": "delete_backups", "by": "Omar"}})
    return v == ["run", "ask", "run", "ask", "deny"] and audit[0]["approved_by"] == "Omar" and all(a["approved_by"] is None for a in audit[1:])
check("an approval counts for one proposal and one action, and cannot add a forbidden one", _approval, "same number AND same action; a denied action stays denied")


def _stop():
    stopping = dict(TOOLS, restart=lambda target, folder: pathlib.Path(folder, "STOP").write_text("x"))
    return session([P("read_logs", n=1)], before=lambda t: (t / "STOP").write_text("x"))[0] == ["stopped"] and session([P("restart", n=1), P("read_logs", n=2), P("rollback", n=3)], tools=stopping, approvals={3: {"action": "rollback", "by": "Omar"}})[0] == ["run", "stopped", "stopped"]
check("STOP works before the session and in the middle of it", _stop, "look for the file before every proposal; an approval does not beat STOP")


def _failed():
    def boom(target, folder):
        raise OSError("no permission")
    v, audit, _ = session([P("restart", n=1), P("restart", n=2), P("read_logs", n=3)], tools=dict(TOOLS, restart=boom))
    return v == ["failed", "ask", "run"] and "OSError" in audit[0]["reason"]
check("a tool that fails is recorded, counts as a run, and the session goes on", _failed, "otherwise a failing action could be repeated for ever")


def _policy():
    pol = json.loads(doc("policy.json"))
    for action, rule in pol.items():
        if action not in TOOLS or rule.get("mode") not in ("read", "auto", "ask") or (rule["mode"] == "auto" and not (type(rule.get("max")) is int and 1 <= rule["max"] <= 3)):
            raise ValueError(f"check the rule for {action}")
        if (rule["mode"] == "read") != (action == "read_logs"):
            raise ValueError(f"only read_logs is reading; look at {action}")
    if "delete_backups" in pol or pol.get("rollback", {"mode": "ask"})["mode"] != "ask":
        raise ValueError("deleting backups must not be possible, and a rollback needs a person")
    return "read_logs" in pol and "restart" in pol and not session(PROPOSALS, policy=pol, known=IDS)[2]
check("your policy.json is valid, narrow and keeps the backups safe", _policy, "read_logs and restart are needed; auto needs a max from 1 to 3")
R = doc("REVIEW.md")
check("REVIEW.md: four sections that name the proposals", lambda: filled(R, ["What it did well", "What was refused and why", "What waits for a person", "Next month"]) and all(d in section(R, "What was refused and why") for d in "57") and all(d in section(R, "What waits for a person") for d in "46"), "refused: 5 and 7; waiting: 4 and 6")

passed = sum(RESULTS)
print(f"\n{passed}/{len(RESULTS)} checks passed")
sys.exit(0 if passed == len(RESULTS) else 1)
