"""Check script for M01-06. Standard library only (pytest, ruff and mypy must be installed).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
PROTECTED = {"tests/test_stats.py": "3bf4466b34814e2a03bdcacb5631ef67e77aa16234955dc6ec8337fb85ac0314", "tests/test_report.py": "39fcd497b1c20b5e58a1f883f0dfe0760a079c5c7879a6d9165a5e0ba2e60d03"}
FAMILIES = ["E", "F", "I", "B", "UP", "A"]
BLANKET = {"ALL", "E", "F", "I", "B", "UP", "A", "W", "C", "N", "S", "D", "PL", "RUF"}
REQUIRED_CODES = ["F401", "I001", "B006", "A002"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def run(args: list[str], cwd: Path = ROOT) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, timeout=300)


def tail(res: subprocess.CompletedProcess) -> str:
    lines = (res.stdout.strip() or res.stderr.strip()).splitlines()
    return (lines[-1] if lines else "(no output)")[:110]


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((ROOT / r).exists() and sha256(ROOT / r) == d for r, d in PROTECTED.items()),
        "the tests are unchanged", "restore tests/ from the original lab")

    try:
        cfg = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    except Exception as exc:
        cfg = {}
        print("pyproject.toml problem:", exc)
    ruff = cfg.get("tool", {}).get("ruff", {})
    lint = ruff.get("lint", {})
    chosen = set(lint.get("select", [])) | set(lint.get("extend-select", []))
    missing = [f for f in FAMILIES if f not in chosen]
    add(not missing, "ruff is configured in pyproject.toml with the rule families E, F, I, B, UP, A",
        "[tool.ruff.lint] select = [...]; missing: " + ", ".join(missing))
    ignores = list(lint.get("ignore", [])) + [c for v in lint.get("per-file-ignores", {}).values() for c in v]
    wide = [i for i in ignores if i in BLANKET]
    add(not wide, "no blanket ignore of a whole rule family", "do not ignore: " + ", ".join(wide))
    add(cfg.get("tool", {}).get("mypy", {}).get("strict") is True, "mypy is configured in pyproject.toml with strict = true",
        "add [tool.mypy] with strict = true")

    sources = list((ROOT / "src").rglob("*.py")) + list((ROOT / "tests").rglob("*.py"))
    text = "\n".join(p.read_text(encoding="utf-8") for p in sources)
    noqa = re.findall(r"#\s*noqa(:[^\n]*)?", text)
    bad_noqa = [n for n in noqa if not n or not re.search(r"[A-Z]+\d+", n)]
    add("ruff: noqa" not in text and "type: ignore" not in text and not bad_noqa and len(noqa) <= 1,
        "no silencing: no file-level noqa, no `type: ignore`, at most one `# noqa: CODE`",
        "fix the code, or ignore one specific rule in the config with a reason")

    for label, args in (("ruff check finds no problems", ["-m", "ruff", "check", "--no-cache", "src", "tests"]),
                        ("ruff format --check finds nothing to reformat", ["-m", "ruff", "format", "--check", "--no-cache", "src", "tests"]),
                        ("mypy finds no problems", ["-m", "mypy", "src"]),
                        ("the tests pass", ["-m", "pytest", "-q", "-p", "no:cacheprovider"])):
        res = run(args)
        add(res.returncode == 0, label, tail(res))

    script = ROOT / "checks.py"
    if not script.exists():
        add(False, "checks.py exists and runs every check with one command", "write checks.py: ruff check, ruff format --check, mypy, pytest")
        add(False, "checks.py can fail (it stops a planted unused import)", "")
    else:
        ok = run(["checks.py"])
        add(ok.returncode == 0, "checks.py exists and runs every check with one command", tail(ok))
        tmp = Path(tempfile.mkdtemp(prefix="m0106_"))
        try:
            work = tmp / "lab"
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".venv", "__pycache__", ".mypy_cache", ".ruff_cache", ".pytest_cache"))
            stats = work / "src" / "qualitylab" / "stats.py"
            stats.write_text("import os\n" + stats.read_text(encoding="utf-8"), encoding="utf-8")
            planted = run(["checks.py"], cwd=work)
            add(planted.returncode != 0, "checks.py can fail (it stops a planted unused import)",
                "your script must exit non-zero when any check fails, and call tools with sys.executable -m ruff / mypy / pytest")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    dec = ROOT / "DECISIONS.md"
    if not dec.exists():
        add(False, "DECISIONS.md exists", "copy DECISIONS.template.md to DECISIONS.md")
        add(False, "DECISIONS.md: every original finding has a decision", "")
        add(False, "DECISIONS.md: one thing these tools cannot catch", "")
    else:
        t = dec.read_text(encoding="utf-8")
        add(True, "DECISIONS.md exists")
        body = section(t, "Findings and decisions") or ""
        absent = [c for c in REQUIRED_CODES if c not in body]
        has_up = re.search(r"UP0\d\d", body) is not None
        add(not absent and has_up and words(body) >= 40, "DECISIONS.md: every original finding has a decision (F401, I001, B006, A002, a UP rule; 40+ words)",
            "missing: " + ", ".join(absent + ([] if has_up else ["a UP rule"])))
        cant = section(t, "One thing these tools cannot catch") or ""
        add(words(cant) >= 15, "DECISIONS.md: one thing these tools cannot catch (15+ words)", "name a bug that ruff, mypy and the tests would all pass")

    print("\nM01-06 check\n" + "-" * 40)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name)
        if not ok and hint:
            print("    hint:", hint)
    passed = sum(ok for ok, _, _ in results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
