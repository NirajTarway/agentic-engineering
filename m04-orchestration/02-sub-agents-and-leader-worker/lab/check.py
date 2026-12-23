"""Check script for M04-02. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
import re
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
PLACEHOLDER = "(write here)"
SPEC_TESTS = ROOT / "tests" / "test_report_spec.py"
MUTANTS = ["m1_ascending", "m2_tie_last", "m3_empty_crash"]

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}

PROBE = r"""
import json
from tally.expenses import Expense
from tally.report import build_report
e = [Expense("Zoe", "a", 700), Expense("Amy", "b", 700), Expense("Bo", "c", 1500), Expense("Amy", "d", 100)]
before = list(e)
out = {"r": build_report(e), "empty": build_report([]), "same": e == before}
print(json.dumps(out))
"""
PROBE_EXPECT = {
    "r": "Tally report\nExpenses: 4\nTotal: 30.00\nBiggest: c (Bo, 15.00)\nBy payer:\n  Bo: 15.00\n  Amy: 8.00\n  Zoe: 7.00",
    "empty": "Tally report\nExpenses: 0\nTotal: 0.00\nBiggest: none\nBy payer:",
    "same": True,
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def field(block: str, name: str) -> str:
    m = re.search(rf"\*\*{name}:\*\*[ \t]*(.*?)(?=^\*\*\w[\w ]*:\*\*|\Z)", block, re.M | re.S)
    return m.group(1).strip() if m else ""


def pytest(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                          cwd=cwd, capture_output=True, text=True, timeout=300)


def count_tests(path: Path) -> int:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return 0
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test"))


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given tests are untouched", "Restore the given tests; new tests go in tests/test_report_spec.py.")

    bf = ROOT / "BRIEFS.md"
    text = bf.read_text(encoding="utf-8") if bf.exists() else ""
    check(bool(text), "BRIEFS.md exists", "Copy BRIEFS.template.md to BRIEFS.md.")
    blocks = {k: section(text, name) for k, name in
              (("A", "Worker A: code"), ("B", "Worker B: tests"), ("C", "Worker C: review"))}
    for k, blk in blocks.items():
        fields = {f: field(blk, f) for f in ("Goal", "Inputs", "Done when", "Return")}
        ok = all(words(v) >= 4 for v in fields.values())
        check(ok, f"Brief {k}: all four fields filled (Goal, Inputs, Done when, Return)",
              "Each field needs at least 4 real words.")
        check(0 < words(blk) <= 200, f"Brief {k}: short and narrow (under 200 words)",
              "A brief is not an essay: goal, inputs, done-when, return.")
    a_in, b_in = field(blocks["A"], "Inputs"), field(blocks["B"], "Inputs")
    check(bool(re.search(r"SPEC", a_in, re.I)) and bool(re.search(r"not|never|don'?t", blocks["A"], re.I))
          and bool(re.search(r"test", blocks["A"], re.I)),
          "Brief A: gets the spec, and is told not to touch tests",
          "Worker A writes code from REPORT_SPEC.md and must not edit or write the tests.")
    check(bool(re.search(r"SPEC", b_in, re.I)) and not re.search(r"report\.py|src/", b_in, re.I),
          "Brief B: gets the spec only, NOT the implementation",
          "Tests written from the spec are independent evidence; tests written from the code only repeat it.")
    check(bool(re.search(r"severity|file:line|high|medium|low", field(blocks["C"], "Return"), re.I))
          and bool(re.search(r"SPEC", field(blocks["C"], "Inputs"), re.I)),
          "Brief C: gets the spec and returns findings with severity or location",
          "Ask the reviewer for a list: where, what, how serious.")

    impl = ROOT / "src" / "tally" / "report.py"
    check(impl.exists(), "src/tally/report.py exists", "Worker A's result goes here.")
    n = count_tests(SPEC_TESTS)
    check(n >= 6, f"tests/test_report_spec.py has at least 6 tests (found {n})", "Worker B's result goes here.")
    if impl.exists() and n >= 1:
        r = pytest(ROOT)
        tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest`; read the first failure.")
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        pr = subprocess.run([sys.executable, "-c", PROBE], cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
        try:
            got = json.loads(pr.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            got = {}
        check(got == PROBE_EXPECT, "The implementation matches the spec on inputs the tests never use",
              "Run build_report on your own examples and compare with every rule (ties, order, empty).")
        killed = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "lab"
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
                ".venv", "__pycache__", ".pytest_cache", "*.egg-info"))
            for m in MUTANTS:
                shutil.copy(ROOT / "mutants" / f"{m}.py", work / "src" / "tally" / "report.py")
                killed.append(pytest(work, "tests/test_report_spec.py").returncode != 0)
        for m, k in zip(MUTANTS, killed):
            check(k, f"Worker B's tests catch the buggy version {m}",
                  "The tests passed on a wrong implementation. Which rule in the spec would expose it?")
    else:
        for name in ("All tests pass", "The implementation matches the spec", *(f"Tests catch {m}" for m in MUTANTS)):
            check(False, name, "Needs the implementation and the tests first.")

    vf = ROOT / "VERDICT.md"
    vt = vf.read_text(encoding="utf-8") if vf.exists() else ""
    check(bool(vt), "VERDICT.md exists", "Copy VERDICT.template.md to VERDICT.md.")
    check(words(section(vt, "What the reviewer (worker C) found")) >= 20, "Verdict: what the reviewer found (20+ words)", "")
    mine = section(vt, "What I checked myself")
    check(words(mine) >= 20 and bool(re.search(r"pytest|python|git diff|ran|read", mine, re.I)),
          "Verdict: what you checked yourself (20+ words, names what you ran or read)", "")
    check(words(section(vt, "Where a brief fell short")) >= 20, "Verdict: where a brief fell short (20+ words)",
          "Even good briefs miss something; say what and how you would fix the brief.")
    check(bool(re.search(r"approve|request changes|reject", section(vt, "Verdict"), re.I))
          and words(section(vt, "Verdict")) >= 10, "Verdict: a decision with a reason", "")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
