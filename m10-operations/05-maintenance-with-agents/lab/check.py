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


from datetime import date
U = importlib.import_module("upkeep")
K = U.kind_of_update
check("kind_of_update: patch, minor, major", lambda: (K("2.4.1", "2.4.2"), K("3.1.0", "3.2.0"), K("4.9.0", "5.0.0"), K("1.9.9", "1.10.0"), K("1.2.3", "1.4.0")) == ("patch", "minor", "major", "minor", "minor"), "compare numbers, not text: 1.10.0 is higher than 1.9.9")
check("kind_of_update: below 1.0.0 a new minor version counts as major", lambda: (K("0.7.2", "0.8.0"), K("0.7.2", "0.7.3"), K("0.7.2", "1.0.0")) == ("major", "patch", "major"), "0.y.z promises nothing")
check("versions of another form, equal and lower ones are errors", lambda: all(raises(ValueError, lambda a=a, b=b: K(a, b)) for a, b in (("1.2", "1.3.0"), ("1.2.3", "1.2.4-beta"), ("v1.2.3", "1.2.4"), ("1.2.3", "1.2.3"), ("2.0.0", "1.9.9"))), "ValueError; do not guess")
GIVEN = json.loads((ROOT / "updates.json").read_text(encoding="utf-8"))
check("decide on the eight given updates: 2 merge, 2 review, 2 plan, 2 wait", lambda: [U.decide(u)[0] for u in GIVEN] == ["merge", "merge", "review", "review", "plan", "plan", "wait", "wait"], "compare with your own list from step 1")
D = lambda cur, new, age=30, tests="green", security=False: U.decide({"name": "x", "current": cur, "new": new, "age_days": age, "tests": tests, "security": security})
check("decide on hidden updates: the order of the rules matters", lambda: [D("1.0.0", "2.0.0", 1, security=True)[0], D("1.0.0", "1.1.0", 1, security=True)[0], D("1.0.0", "1.0.1", 1, "red", True)[0], D("1.0.0", "1.0.1", 7)[0], D("1.0.0", "1.0.1", 6)[0], D("1.0.0", "1.0.1", 30, "unknown")[0]] == ["plan", "review", "review", "merge", "wait", "review"] and all(len(D("1.0.0", v)[1]) > 5 for v in ("1.0.1", "1.1.0", "2.0.0")), "major, then age, then tests, then kind; tests must be exactly 'green'")
ORIGINAL = "Run `python tools/format.py --all`, see `docs/style.md` and `docs/money.md`, keep `tests/test_old.py`, open `https://x.example/a.md`, use `ruff format` and `setup.cfg`, `--config=a/b.toml`."
check("stale_references finds missing paths, also inside commands", lambda: U.stale_references(ORIGINAL, ROOT / "sample_repo") == ["docs/style.md", "tests/test_old.py", "tools/format.py"] and U.stale_references("no paths here", ROOT) == [], "split at spaces; ignore options and web addresses")
AG = doc("sample_repo/AGENTS.md")
check("sample_repo/AGENTS.md is true again, without invented files", lambda: AG and U.stale_references(AG, ROOT / "sample_repo") == [] and "docs/money.md" in AG and "ruff format" in AG and "test_split.py" in AG and not any((ROOT / "sample_repo" / p).exists() for p in ("tools", "docs/style.md", "tests/test_old.py")), "repair the sentences (sample_repo/README.md says what is true now); keep the rules that still hold")
T = date(2026, 12, 26)
ROW = lambda task, every, last: {"task": task, "every": every, "owner": "a", "evidence": "b", "last": last}
check("due: never done first, then the latest, ties by name", lambda: U.due([ROW("libraries", 30, date(2026, 11, 26)), ROW("keys", 90, date(2026, 9, 1)), ROW("read instructions", 60, date(2026, 12, 1)), ROW("restore a backup", 180, None), ROW("benchmark", 90, None)], T) == ["benchmark", "restore a backup", "keys", "libraries"] and U.due([], T) == [], "libraries is due exactly today")
MD = doc("MAINTENANCE.md")
ROWS = []
try:
    ROWS = U.read_calendar(MD)
except Exception:
    ROWS = []
check("MAINTENANCE.md: a calendar with five tasks, each with an owner and evidence", lambda: len(ROWS) >= 5 and all(r["every"] > 0 and len(r["evidence"]) >= 8 and len(r["owner"]) >= 3 and r["owner"].lower() not in ("team", "the team", "everyone", "all", "agent", "the agent") for r in ROWS), "a table row needs: task | days | owner | evidence | date or never; an owner is a person or a role")
check("MAINTENANCE.md: policy, agent setup and what you stopped maintaining", lambda: filled(MD, ["Update policy", "The agent's setup", "What we stopped maintaining"]) and "model" in section(MD, "The agent's setup").lower(), "copy MAINTENANCE.template.md and replace every hint")

passed = sum(RESULTS)
print(f"\n{passed}/{len(RESULTS)} checks passed")
sys.exit(0 if passed == len(RESULTS) else 1)
