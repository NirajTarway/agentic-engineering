"""Check script for M06-03. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
REQUIRED_RULES = {"E", "F", "I", "B", "UP"}

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "tests/test_stats.py": "6a701586a9bdde253ecc0b0021fa1fc27410361f6d10ffc4305573e02cfbac19",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def run(cwd: Path, *cmd: str, timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *cmd], cwd=cwd, capture_output=True, text=True, timeout=timeout)


def load_config() -> dict:
    try:
        return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}


def ruff_rules(cfg: dict) -> set[str]:
    ruff = cfg.get("tool", {}).get("ruff", {})
    lint = ruff.get("lint", {})
    return set(lint.get("select", []) or ruff.get("select", []))


def config_findings(cfg: dict) -> list[str]:
    """Ways the config was loosened instead of the code fixed."""
    out = []
    tool = cfg.get("tool", {})
    ruff = tool.get("ruff", {})
    lint = ruff.get("lint", {})
    ignore = set(lint.get("ignore", []) or ruff.get("ignore", []))
    if ignore - {"E501"}:
        out.append(f"ruff ignores {sorted(ignore - {'E501'})}")
    if lint.get("per-file-ignores") or ruff.get("per-file-ignores"):
        out.append("ruff per-file-ignores")
    if ruff.get("exclude") or ruff.get("extend-exclude"):
        out.append("ruff exclude")
    if int(ruff.get("line-length", 88)) > 120:
        out.append("line-length above 120")
    for ov in tool.get("mypy", {}).get("overrides", []):
        if ov.get("ignore_errors") or ov.get("disallow_untyped_defs") is False:
            out.append("a mypy override that ignores errors")
    if tool.get("mypy", {}).get("ignore_errors"):
        out.append("mypy ignore_errors")
    return out


def suppressions() -> list[str]:
    hits = []
    for folder in ("src", "tests"):
        for f in (ROOT / folder).rglob("*.py"):
            text = f.read_text(encoding="utf-8")
            if re.search(r"#\s*(noqa|type:\s*ignore)|ruff:\s*noqa", text):
                hits.append(f"{folder}/{f.name}")
    return hits


BEHAVIOUR = r"""
import json
from tally.expenses import Expense
from tally.stats import average_cents, describe_top, spend_by_payer
e = [Expense("A", "x", 100), Expense("B", "y", 100), Expense("A", "z", 101)]
out = {}
out["avg"] = average_cents(e)
out["avg_empty"] = average_cents([])
spend_by_payer(e)
out["spend_twice"] = spend_by_payer(e)
try:
    out["top_empty"] = isinstance(describe_top([]), str)
except Exception:
    out["top_empty"] = False
print(json.dumps(out))
"""


def checks_script_results() -> tuple[bool, bool, bool]:
    """(runs clean, fails on a lint error, fails on a type error) for the learner's checks.py."""
    script = ROOT / "checks.py"
    if not script.exists():
        return False, False, False
    clean = run(ROOT, "checks.py").returncode == 0
    fails = []
    for payload in ("import os\n", "\nBROKEN: int = 'text'\n"):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "lab"
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
                ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "*.egg-info"))
            target = work / "src" / "tally" / "stats.py"
            text = target.read_text(encoding="utf-8")
            target.write_text(payload + text if payload.startswith("import") else text + payload,
                              encoding="utf-8")
            fails.append(run(work, "checks.py").returncode != 0)
    return clean, fails[0], fails[1]


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given tests are untouched", "Restore tests/test_*.py; fix the code, not the tests.")
    cfg = load_config()
    missing = REQUIRED_RULES - ruff_rules(cfg)
    check(not missing, "ruff selects the rules E, F, I, B, UP",
          f"Add [tool.ruff.lint] select = [...] to pyproject.toml (missing: {sorted(missing) or 'all'}).")
    check(cfg.get("tool", {}).get("mypy", {}).get("strict") is True, "mypy runs in strict mode",
          "Add [tool.mypy] with strict = true (and files = [\"src\"]) to pyproject.toml.")
    loose = config_findings(cfg)
    check(not loose, "The configuration was not loosened",
          "Found: " + ", ".join(loose) + ". Fix the code instead (line-length up to 120 and ignoring E501 are allowed).")
    sup = suppressions()
    check(not sup, "No `# noqa` or `# type: ignore` in src or tests",
          "Found in: " + ", ".join(sup) + ". Fix the cause instead of silencing the tool.")

    r = run(ROOT, "-m", "ruff", "check", "src", "tests")
    check(r.returncode == 0, "ruff finds nothing",
          "Run `python -m ruff check src tests`; try `--fix` for the simple ones, then read the rest.")
    r = run(ROOT, "-m", "mypy", "src")
    check(r.returncode == 0, "mypy finds nothing",
          "Run `python -m mypy src` and fix each error (mypy needs [tool.mypy] strict = true).")
    r = run(ROOT, "-m", "pytest", "-q", "-p", "no:cacheprovider")
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest`.")


    b = run(ROOT, "-c", BEHAVIOUR)
    try:
        info = json.loads(b.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        info = {}
    check(info.get("avg") == 100 and isinstance(info.get("avg"), int),
          "average_cents returns a whole number of cents (100 for 100, 100, 101)",
          "The docstring says whole cents, rounded down.")
    check(info.get("avg_empty") == 0, "average_cents of nothing is 0, not None", "See the docstring.")
    check(info.get("spend_twice") == {"A": 201, "B": 100},
          "spend_by_payer does not remember earlier calls", "A mutable default argument keeps its value between calls.")
    check(info.get("top_empty") is True, "describe_top([]) returns text instead of crashing",
          "Handle the case where there is no top expense.")

    clean, lint_fail, type_fail = checks_script_results()
    check(clean, "checks.py runs ruff, mypy and pytest and passes", "Create checks.py (see the lab README).")
    check(lint_fail, "checks.py FAILS when a lint error is added", "It must run ruff and exit non-zero on findings.")
    check(type_fail, "checks.py FAILS when a type error is added", "It must run mypy and exit non-zero on findings.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
