"""Check script for M03-02. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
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
FINDINGS = ROOT / "tests" / "test_manual_findings.py"

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def run_tally(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), PYTHONIOENCODING="utf-8")
    return subprocess.run([sys.executable, "-m", "tally.cli", *args], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=30)


def clean_error(r: subprocess.CompletedProcess, code: int = 2) -> bool:
    return r.returncode == code and "Traceback" not in r.stderr and r.stderr.strip().startswith("error")


def scenarios() -> list[tuple[bool, str, str]]:
    out: list[tuple[bool, str, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        f = str(t / "t.json")
        r = run_tally(t, "--file", f, "add", "Asha", "Pizza", "abc")
        out.append((clean_error(r), "bad amount `abc`: exit 2 and a one-line error", ""))
        r = run_tally(t, "--file", f, "add", "Asha", "Pizza", "12.50")
        r2 = run_tally(t, "--file", f, "list")
        out.append((r.returncode == 0 and r2.returncode == 0 and "12.50" in r2.stdout and "total" in r2.stdout,
                    "normal use: add 12.50, list shows it with a total", ""))
        r = run_tally(t, "--file", str(t / "a.json"), "add", "Asha", "Pizza", "12.345")
        out.append((clean_error(r) and not (t / "a.json").exists(),
                    "`12.345` (more than 2 decimals): exit 2, nothing saved",
                    "Silent rounding loses money. Reject, and do not write the file."))
        for bad in ("inf", "nan"):
            r = run_tally(t, "--file", str(t / "b.json"), "add", "Asha", "Pizza", bad)
            out.append((clean_error(r), f"amount `{bad}`: exit 2 and a one-line error", ""))
        empty = t / "empty.json"
        empty.write_text("", encoding="utf-8")
        r = run_tally(t, "--file", str(empty), "list")
        out.append((r.returncode == 0 and "Traceback" not in r.stderr and "0.00" in r.stdout,
                    "empty data file: `list` exits 0 and shows total 0.00",
                    "An empty file means no expenses yet."))
        corrupt = t / "corrupt.json"
        corrupt.write_text("{bad", encoding="utf-8")
        r = run_tally(t, "--file", str(corrupt), "list")
        out.append((clean_error(r), "corrupt data file: `list` exits 2 and a one-line error", ""))
        r = run_tally(t, "--file", str(corrupt), "add", "Asha", "Pizza", "5")
        out.append((clean_error(r) and corrupt.read_text(encoding="utf-8") == "{bad",
                    "corrupt data file: `add` exits 2 and does NOT overwrite the file",
                    "Never destroy data you could not read."))
        r = run_tally(t, "--file", str(t / "nodir" / "t.json"), "add", "Asha", "Pizza", "5")
        out.append((clean_error(r), "folder of the data file does not exist: exit 2 and a one-line error", ""))
    return out


def scenario_table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5 or set("".join(cells)) <= set("-: ") or cells[0].lower() in ("#", ""):
            continue
        rows.append(cells)
    return rows


def count_tests(path: Path) -> int:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return 0
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test"))


def failed_on_original() -> int:
    """How many of the learner's finding-tests fail on the ORIGINAL (unfixed) code."""
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "lab"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
            ".venv", "__pycache__", ".pytest_cache", "*.egg-info"))
        for name in ("cli.py", "expenses.py"):
            shutil.copy(ROOT / "original" / name, work / "src" / "tally" / name)
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                            "tests/test_manual_findings.py"], cwd=work, capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) failed", r.stdout)
    return int(m.group(1)) if m else 0


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "Existing tests are untouched",
          "Put new tests in tests/test_manual_findings.py; do not edit the given test files.")

    sc = ROOT / "SCENARIOS.md"
    rows = scenario_table_rows(sc.read_text(encoding="utf-8")) if sc.exists() else []
    rows = [r for r in rows if not any(PLACEHOLDER in c or not c for c in r[:5])]
    check(len(rows) >= 5, f"SCENARIOS.md has at least 5 filled rows (found {len(rows)})",
          "Copy SCENARIOS.template.md to SCENARIOS.md and record what you really ran and saw.")
    bugs = [r for r in rows if "bug" in r[4].lower()]
    check(len(bugs) >= 3, f"... and at least 3 of them are marked BUG (found {len(bugs)})",
          "Keep trying odd inputs: empty file, huge/odd numbers, missing folder, broken data file.")
    check(all(len(r[3]) >= 8 for r in rows) and bool(rows), "... each row says what actually happened",
          "Write the observed output, not 'it failed'.")

    n = count_tests(FINDINGS)
    check(n >= 3, f"tests/test_manual_findings.py has at least 3 tests (found {n})",
          "One regression test per finding, in tests/test_manual_findings.py.")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest` and read the first failure.")
    nfail = failed_on_original() if n >= 1 else 0
    check(nfail >= 3, f"Your new tests catch the original bugs ({nfail} fail on the unfixed code)",
          "A regression test must FAIL on the buggy code. Write it before the fix (red, then green).")

    for ok, name, hint in scenarios():
        check(ok, "Real use: " + name, hint or "Run this by hand in a scratch folder and look at the output.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
