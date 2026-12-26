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


import os
D = importlib.import_module("deploy")
KEY = "sk-FAKE-for-lab-only"
ENV = {**{k: v for k, v in os.environ.items() if k not in ("TALLY_REGION", "PORT")}, "TALLY_KEY": KEY}
STARTED, real = [], subprocess.Popen


class Recorder(real):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        STARTED.append(self)


subprocess.Popen = Recorder
B = ROOT / "builds"
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    A, R = pathlib.Path(tmp) / "a", pathlib.Path(tmp) / "r"

    def _install():
        ok = D.install(B / "1.0.0", A) == "1.0.0" and (A / "releases/1.0.0/app.py").exists()
        (A / "releases/1.0.0/marker").write_text("x")
        return ok and raises(FileExistsError, lambda: D.install(B / "1.0.0", A)) and (A / "releases/1.0.0/marker").exists()
    check("install copies a build and refuses to overwrite a version", _install, "releases/<folder name>; FileExistsError")
    first = {}

    def _deploy():
        first.update(D.deploy(B / "1.0.0", R, ENV, seconds=20))
        return first == {"ok": True, "version": "1.0.0", "reason": "ok"} and D.current(R) == "1.0.0" and D.deploy(B / "1.1.0", R, ENV, seconds=20)["ok"] and D.current(R) == "1.1.0"
    check("two good builds go live, one after the other", _deploy, "install, healthy, switch")

    def bad(version, reason, seconds):
        def run():
            r = D.deploy(B / version, R, ENV, seconds=seconds)
            return r["ok"] is False and r["version"] == version and re.search(reason, r["reason"]) and D.current(R) == "1.1.0"
        return run
    check("a build that never gets ready is refused; the old version stays live", bad("1.2.0", "not ready after 3 seconds", 3), "503 means: ask again until the time is over")
    check("a build that crashes is refused, with its exit code", bad("1.3.0", "exit code 3", 20), "look at process.poll() before each question; do not wait for the full time")
    check("a build that reports the wrong version is refused", bad("1.4.0", "reports version 1.1.0", 20), "the folder name is the truth; compare it with the answer")
    check("every process was started without a shell and stopped again", lambda: len(STARTED) >= 5 and all(p.poll() is not None for p in STARTED) and all(isinstance(p.args, (list, tuple)) for p in STARTED), "terminate and wait in a finally block")
    check("the pointer is replaced in one step and leaves no temporary file", lambda: sorted(p.name for p in R.iterdir()) == ["current", "history.jsonl", "releases"] and "os.replace" in doc("deploy.py"), "write a temporary file, then os.replace")
    check("the history has one line per switch and no secret", lambda: [json.loads(x) for x in (R / "history.jsonl").read_text().splitlines()] == [{"action": "deploy", "version": "1.0.0"}, {"action": "deploy", "version": "1.1.0"}] and KEY not in json.dumps(first), "refused builds do not appear: they were never live")
    check("rollback returns to the version before", lambda: D.rollback(R) == "1.0.0" and D.current(R) == "1.0.0", "current was 1.1.0")
    check("a second rollback does not jump back to the version you left", lambda: D.rollback(R) is None and D.current(R) == "1.0.0" and D.rollback(pathlib.Path(tmp) / "none") is None, "nothing to go back to: return None and change nothing")

    def _again():
        (R / "builds").mkdir()
        import shutil
        shutil.copytree(B / "1.1.0", R / "builds/1.5.0")
        p = R / "builds/1.5.0/app.py"
        p.write_text(p.read_text(encoding="utf-8").replace('"1.1.0"', '"1.5.0"'), encoding="utf-8")
        return D.deploy(R / "builds/1.5.0", R, ENV, seconds=20)["ok"] and D.rollback(R) == "1.0.0" and D.rollback(R) is None
    check("after a rollback and a new deployment, the way back skips the bad version", _again, "1.0.0, 1.1.0 (rolled back), 1.5.0: back from 1.5.0 means 1.0.0")
subprocess.Popen = real
T = doc("DEPLOY.md")
check("DEPLOY.md: four sections, with the rollback command", lambda: filled(T, ["Who approves", "What is checked", "How to go back", "What the agent may not do"]) and "--rollback" in section(T, "How to go back"), "copy DEPLOY.template.md and replace every hint")

passed = sum(RESULTS)
print(f"\n{passed}/{len(RESULTS)} checks passed")
sys.exit(0 if passed == len(RESULTS) else 1)
