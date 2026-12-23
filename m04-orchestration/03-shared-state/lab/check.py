"""Check script for M04-03. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
FIELDS = ["Did", "State", "Decisions", "Next", "Watch out"]

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def pytest(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                          cwd=ROOT, capture_output=True, text=True, timeout=300)


def sessions(text: str) -> dict[int, str]:
    parts = re.split(r"^###[ \t]+Session[ \t]+(\d+)[^\n]*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def entry_field(entry: str, name: str) -> str:
    m = re.search(rf"^\s*[-*]\s*\*\*{re.escape(name)}:\*\*[ \t]*(.*?)(?=^\s*[-*]\s*\*\*|\Z)", entry, re.M | re.S)
    return m.group(1).strip() if m else ""


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given tests are untouched", "Restore the given tests.")

    pf = ROOT / "PLAN.md"
    plan = pf.read_text(encoding="utf-8") if pf.exists() else ""
    check(bool(plan), "PLAN.md exists", "Copy PLAN.template.md to PLAN.md.")
    check(words(section(plan, "Goal")) >= 8, "PLAN.md: a goal (8+ words)", "")
    tasks = section(plan, "Tasks")
    done = {t: bool(re.search(rf"^\s*-\s*\[[xX]\]\s*{t}\b", tasks, re.M)) for t in ("S1", "S2", "S3")}
    check(all(done.values()), "PLAN.md: S1, S2 and S3 are all ticked off",
          "Tick a task only when its acceptance test passes; update PLAN.md at the end of each session.")
    d1 = re.search(r"D1:[^\n]*?[\"'`“]([a-z]+)[\"'`”]", section(plan, "Decisions"))
    check(bool(d1), "PLAN.md: decision D1 names the unknown-category label in quotes", 'e.g. D1: unknown is "other" because ...')
    rules = section(plan, "Rules for every session")
    check(bool(re.search(r"PLAN\.md", rules)) and bool(re.search(r"PROGRESS\.md", rules))
          and bool(re.search(r"read", rules, re.I)) and bool(re.search(r"update|write|append", rules, re.I)),
          "PLAN.md: rules say every session reads both files first and updates them last",
          "Name PLAN.md and PROGRESS.md, and say read at the start, update at the end.")

    lf = ROOT / "PROGRESS.md"
    log = lf.read_text(encoding="utf-8") if lf.exists() else ""
    check(bool(log), "PROGRESS.md exists", "Copy PROGRESS.template.md to PROGRESS.md.")
    ses = sessions(log)
    check(len(ses) >= 3, f"PROGRESS.md has at least 3 session entries (found {len(ses)})",
          "One `### Session N` entry per session, written at its end.")
    complete = all(all(words(entry_field(ses.get(i, ""), f)) >= 1 for f in FIELDS) for i in (1, 2, 3))
    check(complete, "Sessions 1 to 3 each have Did, State, Decisions, Next and Watch out filled in",
          "Every field needs content (use 'none' where nothing applies).")
    check(all(words(entry_field(ses.get(i, ""), "Did")) >= 5 and words(entry_field(ses.get(i, ""), "State")) >= 5
              for i in (1, 2, 3)), "Did and State are specific (5+ words each)", "Say what changed and how you know it works.")
    check(bool(re.search(r"\bS2\b", entry_field(ses.get(1, ""), "Next"))) and bool(re.search(r"\bS3\b", entry_field(ses.get(2, ""), "Next"))),
          "Next in session 1 points to S2, and in session 2 to S3", "A hand-off names the next task by its id.")

    log_out = subprocess.run(["git", "log", "--format=%s"], cwd=ROOT, capture_output=True, text=True)
    subjects = log_out.stdout if log_out.returncode == 0 else ""
    check(all(re.search(rf"\b{t}\b", subjects) for t in ("S1", "S2", "S3")),
          "git history: a commit for each of S1, S2 and S3 (named in the message)",
          "Commit at the end of each session, with the task id in the message.")

    r = pytest()
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest`.")
    for n in (1, 2, 3):
        ar = pytest(f"acceptance/step{n}_test.py")
        check(ar.returncode == 0, f"Acceptance test for S{n} passes", f"Run `python -m pytest acceptance/step{n}_test.py`.")

    label = d1.group(1) if d1 else None
    got = ""
    if label:
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        pr = subprocess.run([sys.executable, "-c",
                             "import json;from tally.categories import categorize;print(json.dumps(categorize('zzz-unknown')))"],
                            cwd=ROOT, env=env, capture_output=True, text=True)
        try:
            got = json.loads(pr.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            got = ""
    check(bool(label) and got == label, "The code uses the label recorded in decision D1",
          "The decision in PLAN.md and the code must agree: that is what shared state is for.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
