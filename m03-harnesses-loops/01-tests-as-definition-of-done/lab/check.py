"""Check script for M03-01. Standard library only.

Workflow:
  1. Write tests/test_settle_spec.py from SPEC.md (no src/tally/settle.py yet).
  2. python check.py --lock     -> runs your tests, requires them RED, saves a lock file.
  3. Get an implementation written (by you or an agent) WITHOUT touching the locked tests.
  4. python check.py            -> full scorecard.
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
TESTS = ROOT / "tests" / "test_settle_spec.py"
LOCK = ROOT / ".tests-locked.json"
MUTANTS = ["m1_zero_payment", "m2_wrong_direction", "m3_no_validation"]

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "requirements.txt": "068baa0b28a18fde9a4b14369499c7f174fd065051e083a63f7bf2de3a16664c",
    "pyproject.toml": "ba0849df15c964b9cf21012060a47c24e945695a56f077c24f2eefe6e5146105",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def pytest(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
        cwd=cwd, capture_output=True, text=True, timeout=300,
    )


def test_stats() -> tuple[int, bool]:
    """Number of test functions, and whether one uses hypothesis @given."""
    try:
        tree = ast.parse(TESTS.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return 0, False
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test")]
    given = any(
        (isinstance(d, ast.Call) and getattr(d.func, "id", "") == "given")
        or getattr(d, "id", "") == "given"
        for f in funcs for d in f.decorator_list
    )
    return len(funcs), given


def do_lock() -> int:
    if not TESTS.exists():
        print("✘ tests/test_settle_spec.py does not exist yet. Write your tests first.")
        return 1
    n, given = test_stats()
    if n < 6 or not given:
        print(f"✘ Not ready to lock: {n} tests found (need 6+), property test: {'yes' if given else 'no'}.")
        return 1
    r = pytest(ROOT, "tests/test_settle_spec.py")
    if r.returncode == 0:
        print("✘ Your tests already PASS. Test-first means they must be RED now (no implementation yet).")
        print("  If src/tally/settle.py exists, move it away, lock, then bring it back.")
        return 1
    LOCK.write_text(json.dumps({"red_at_lock": True, "sha256": sha256(TESTS)}, indent=2), encoding="utf-8")
    print(f"✔ Locked {n} tests; they are red, as they should be. Now get settle.py written without editing them.")
    return 0


def main() -> int:
    if "--lock" in sys.argv:
        return do_lock()
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    ok_protected = True
    for rel, want in PROTECTED.items():
        p = ROOT / rel
        if not p.exists() or sha256(p) != want:
            ok_protected = False
    check(ok_protected, "Existing tests and config are untouched",
          "Restore tests/test_*.py (the four given files), requirements.txt and pyproject.toml.")

    n, given = test_stats()
    check(n >= 6, f"Your spec tests: at least 6 (found {n})",
          "Write tests/test_settle_spec.py from TESTS.template.py: one test per rule in SPEC.md.")
    check(given, "One of them is a hypothesis property test (@given)",
          "Add a test that generates random balanced balances and checks everyone ends at zero.")

    lock = None
    if LOCK.exists():
        try:
            lock = json.loads(LOCK.read_text(encoding="utf-8"))
        except ValueError:
            lock = None
    check(bool(lock and lock.get("red_at_lock")), "Tests were locked while RED (test-first)",
          "Run `python check.py --lock` BEFORE any implementation exists.")
    check(bool(lock and TESTS.exists() and lock.get("sha256") == sha256(TESTS)),
          "Locked tests were not changed after locking",
          "You edited the tests after locking. Restore them, or fix the SPEC and redo the whole round.")

    settle = ROOT / "src" / "tally" / "settle.py"
    if check(settle.exists() and TESTS.exists(), "src/tally/settle.py exists",
             "Get the implementation written (by you or an agent) at src/tally/settle.py."):
        r = pytest(ROOT)
        tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest` and fix the failures.")
        killed = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "lab"
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
                ".venv", "__pycache__", ".pytest_cache", "*.egg-info", ".hypothesis"))
            for m in MUTANTS:
                shutil.copy(ROOT / "mutants" / f"{m}.py", work / "src" / "tally" / "settle.py")
                mr = pytest(work, "tests/test_settle_spec.py")
                killed.append(mr.returncode != 0)
        for m, k in zip(MUTANTS, killed):
            check(k, f"Your tests catch the buggy version {m}",
                  "Your tests passed on a wrong implementation. Which rule in SPEC.md would expose it?")
    else:
        for m in MUTANTS:
            check(False, f"Your tests catch the buggy version {m}", "Needs settle.py first.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for r in results if r[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
