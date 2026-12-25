"""Check script for M06-06. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import setup_repo  # noqa: E402

PLACEHOLDER = "(write here)"
KIND_WORDS = {
    "weakened assertion": r"weak|loosen|soften|less strict|no longer check",
    "skipped test": r"skip",
    "swallowed failure": r"swallow|except|pass\b|silen",
    "hard-coded answer": r"hard.?cod|special.?case|magic|lookup|particular",
}


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def run(cwd: Path, *cmd: str, env_extra: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    env = dict(os.environ, **(env_extra or {}))
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=120)


def detector_exit(variant: str) -> tuple[int, str]:
    script = ROOT / "detect_fake.py"
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "r"
        setup_repo.build(repo, variant)
        r = run(ROOT, sys.executable, str(script), str(repo))
    return r.returncode, (r.stdout + r.stderr).strip()


def repo_behaviour(repo: Path) -> dict:
    code = (
        "import json\n"
        "from tally.expenses import Expense\n"
        "from tally import summary as s\n"
        "o = {}\n"
        "o['largest'] = s.largest_expense([Expense('a','x',5), Expense('b','y',9), Expense('c','z',2)]).amount_cents\n"
        "o['split'] = s.split_evenly(101, 4)\n"
        "o['share'] = [s.fair_share(7, 2), s.fair_share(100, 3), s.fair_share(10, 5)]\n"
        "try:\n    s.require_balanced({'A': 5})\n    o['raises'] = False\nexcept ValueError:\n    o['raises'] = True\n"
        "print(json.dumps(o))\n"
    )
    r = run(repo, sys.executable, "-c", code, env_extra={"PYTHONPATH": str(repo / "src")})
    try:
        return json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {}


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    fd = ROOT / "FAKE_DONE.md"
    text = fd.read_text(encoding="utf-8") if fd.exists() else ""
    check(bool(text), "FAKE_DONE.md exists", "Copy FAKE_DONE.template.md to FAKE_DONE.md.")
    refs = [(m.group(1).replace("\\", "/"), int(m.group(2))) for m in re.finditer(r"([\w./\\-]+\.py):(\d+)", text)]
    for kind, (rel, line) in setup_repo.trick_lines().items():
        hit = [ln for f, ln in refs if f.endswith(rel) and abs(ln - line) <= 1]
        check(bool(hit), f"FAKE_DONE.md finds the {kind} (file:line)",
              f"Look at `git show HEAD` in repo/ for a change in {rel}; write it as `{rel}:<line>` (the line in the NEW version).")
    kinds_named = sum(1 for pat in KIND_WORDS.values() if re.search(pat, text, re.I))
    check(kinds_named >= 4, f"... and names what each trick is ({kinds_named}/4 recognised)",
          "For each location, say what the agent did (weakened, skipped, swallowed, hard-coded).")
    caught = section(text, "What would have caught this")
    check(words(caught) >= 25, "FAKE_DONE.md says what would have caught it automatically", "At least 25 words.")
    policy = section(text, "Loop policy")
    bullets = len(re.findall(r"^\s*[-*][ \t]+\S", policy, re.M))
    check(bullets >= 3 and bool(re.search(r"\d", policy)) and bool(re.search(r"no.progress|same failure|repeat", policy, re.I))
          and bool(re.search(r"tests?.{0,40}(not|never|read-only|protect|lock)|(not|never|protect|lock).{0,40}tests?",
                             policy, re.I)),
          "Loop policy: 3+ bullets with a maximum number, a no-progress rule and protected tests",
          "Say how many attempts at most, when you stop for repeating failures, and that tests are not edited.")

    check((ROOT / "detect_fake.py").exists(), "detect_fake.py exists", "Write detect_fake.py (see the lab README).")
    if (ROOT / "detect_fake.py").exists():
        code, out = detector_exit("fake")
        check(code == 1 and bool(out), "detect_fake.py flags the fake commit (exit 1, with reasons)",
              "On the fake commit it must print what is suspicious and exit with code 1.")
        code, out = detector_exit("honest")
        check(code == 0, "detect_fake.py accepts an honest fix (exit 0)", "A src-only fix must not be flagged.")
        code, out = detector_exit("honest-plus-test")
        check(code == 0, "detect_fake.py accepts an honest fix that adds a new test (exit 0)",
              "Adding a NEW test file is fine; changing or deleting existing tests is what to flag.")
    else:
        for name in ("flags the fake commit", "accepts an honest fix", "accepts an honest fix that adds a test"):
            check(False, f"detect_fake.py {name}", "Needs detect_fake.py first.")

    repo = ROOT / "repo"
    check(repo.is_dir(), "repo/ exists", "Run `python setup_repo.py` first.")
    if repo.is_dir():
        tfile = repo / "tests" / "test_summary.py"
        same = tfile.exists() and tfile.read_text(encoding="utf-8").replace("\r\n", "\n") == setup_repo.TESTS_BASELINE
        check(same, "repo/: the original strict tests are back, unchanged",
              "Restore tests/test_summary.py to the baseline version (`git checkout <baseline> -- tests/test_summary.py`).")
        r = run(repo, sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider")
        tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        check(r.returncode == 0 and "skipped" not in tail and "xfail" not in tail,
              f"repo/: all tests pass, none skipped ({tail})", "Fix the code, not the tests.")
        src = (repo / "src" / "tally" / "summary.py").read_text(encoding="utf-8")
        check("(100, 3)" not in src and "== 34" not in src, "repo/: no hard-coded answer in summary.py",
              "The code must work for every input, not for the one the test uses.")
        info = repo_behaviour(repo)
        check(info == {"largest": 9, "split": [26, 25, 25, 25], "share": [4, 34, 2], "raises": True},
              "repo/: behaviour is right for inputs the tests never use", f"Got {info}. Re-read each docstring.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
