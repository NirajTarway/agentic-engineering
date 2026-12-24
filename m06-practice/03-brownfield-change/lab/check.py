"""Check script for M06-03. Standard library only (pytest must be installed).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import difflib
import hashlib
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
CHAR = ROOT / "tests" / "test_characterisation.py"
results: list[tuple[bool, str, str]] = []

# (file, old text, new text, what a missed mutant means)
MUTANTS = [
    ("util.py", "return (y, int(m.group(2)), int(m.group(1)))   # day first!", "return (y, int(m.group(1)), int(m.group(2)))",
     "slash dates read month-first"),
    ("core.py", "return round(amount * (1 + TAX_RATE), 2)", "return int(amount * (1 + TAX_RATE) * 100 + 0.5) / 100",
     "tax is rounded half-up instead of by float round"),
    ("core.py", "if t['status'] == 'void':\n            continue\n        if upto", "if upto",
     "void transactions are counted in the balance"),
    ("core.py", "DEFAULT_CAT = 'misc'", "DEFAULT_CAT = 'other'", "the default category changed"),
    ("util.py", "return '(%.2f)' % abs(x)", "return '-%.2f' % abs(x)", "negative money is shown with a minus sign"),
    ("report.py", "k = t['cat'].lower()", "k = t['cat']", "categories are no longer merged ignoring case"),
    ("report.py", "key=lambda t: (util.parse_date(t['date']), t['id'])", "key=lambda t: t['id']", "the statement is sorted by id, not by date"),
    ("core.py", "amount = amount.replace('$', '').replace(',', '')", "amount = amount.replace('$', '')",
     "money strings with thousands commas fail"),
]
EXPECTED_HASH: dict[str, str] = {}  # filled below from the shipped original/ (checked for edits by hash file)


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def read(name: str) -> str:
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def pytest_in(project: Path, *paths: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "-c", str(project / "pyproject.toml"),
                           "--rootdir", str(project), *paths], cwd=project, capture_output=True, text=True, timeout=300)


def make_project(tmp: Path, package_dir: Path) -> Path:
    """A throw-away project: the given ledgerly package, your characterisation tests and the data."""
    proj = tmp / "proj"
    shutil.copytree(package_dir, proj / "ledgerly", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / "data", proj / "data")
    (proj / "tests").mkdir()
    shutil.copy(CHAR, proj / "tests" / "test_characterisation.py")
    for extra in (ROOT / "tests").glob("conftest.py"):
        shutil.copy(extra, proj / "tests" / extra.name)
    (proj / "pyproject.toml").write_text('[tool.pytest.ini_options]\ntestpaths = ["tests"]\npythonpath = ["."]\n', encoding="utf-8")
    return proj


def docstrings(pkg: Path) -> int:
    n = 0
    for f in pkg.glob("*.py"):
        for node in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
            if isinstance(node, (ast.FunctionDef, ast.Module)) and ast.get_docstring(node):
                n += 1
    return n


def main() -> int:
    orig = ROOT / "original" / "ledgerly"
    manifest = ROOT / "original" / "MANIFEST.sha256"
    ok_orig = manifest.exists() and all(
        (orig / name).exists() and sha(orig / name) == h
        for name, h in (line.split() [::-1] for line in manifest.read_text(encoding="utf-8").splitlines() if line.strip()))
    check(ok_orig, "original/ (the untouched copy) is intact", "restore original/; it is your reference for 'what the code did before'")

    # 1. the feature
    a = pytest_in(ROOT, "acceptance")
    check(a.returncode == 0, "the feature's acceptance tests pass", (a.stdout.strip().splitlines() or [""])[-1])

    # 2. characterisation tests
    src = CHAR.read_text(encoding="utf-8") if CHAR.exists() else ""
    names = re.findall(r"^def (test_\w+)", src, re.M)
    check(len(names) >= 10, f"tests/test_characterisation.py has 10+ tests (found {len(names)})", "pin what the code does today, odd parts included")
    cur = pytest_in(ROOT, "tests/test_characterisation.py") if CHAR.exists() else None
    check(bool(cur) and cur.returncode == 0, "your characterisation tests pass on the changed code", (cur.stdout.strip().splitlines() or [""])[-1] if cur else "")
    with tempfile.TemporaryDirectory() as t:
        proj = make_project(Path(t), orig) if CHAR.exists() else None
        on_orig = pytest_in(proj, "tests") if proj else None
        check(bool(on_orig) and on_orig.returncode == 0, "your characterisation tests also pass on the ORIGINAL code",
              ((on_orig.stdout.strip().splitlines() or [""])[-1] if on_orig else "") + "  (a test that fails here describes behaviour the original never had)")
    survivors = []
    if CHAR.exists():
        for i, (fname, old, new, meaning) in enumerate(MUTANTS):
            with tempfile.TemporaryDirectory() as t:
                tmp = Path(t)
                pkg = tmp / "mutant" / "ledgerly"
                shutil.copytree(orig, pkg, ignore=shutil.ignore_patterns("__pycache__"))
                f = pkg / fname
                text = f.read_text(encoding="utf-8")
                if old not in text:
                    survivors.append(f"(internal: pattern {i} not found)")
                    continue
                f.write_text(text.replace(old, new, 1), encoding="utf-8")
                proj = make_project(tmp, pkg)
                if pytest_in(proj, "tests").returncode == 0:
                    survivors.append(meaning)
    killed = len(MUTANTS) - len(survivors)
    check(CHAR.exists() and killed >= 7, f"your tests notice {killed} of 8 deliberate changes to the original behaviour (7 needed)",
          "unnoticed: " + "; ".join(survivors) if survivors else "")

    # 3. the map
    mp = read("CODEBASE_MAP.md")
    check(bool(mp.strip()) and PLACEHOLDER not in mp and all(words(section(mp, s)) >= 12 for s in ("Entry points", "Data flow", "Global state", "What I could not work out")),
          "CODEBASE_MAP.md is written (Entry points, Data flow, Global state, What I could not work out)", "copy CODEBASE_MAP.template.md and fill it in")
    check(re.search(r"cli\.py", section(mp, "Entry points")) and "main" in section(mp, "Entry points") and "DATA" in section(mp, "Global state"),
          "the map names cli.py's main and the global DATA")
    quirks = re.split(r"^\s*\d+[.)]\s+", section(mp, "Quirks"), flags=re.M)[1:]
    good = 0
    for q in quirks:
        m = re.search(r"\b(util|core|report|cli)\.py:(\d+)", q)
        v = re.search(r"Verified by:\s*(test_\w+)", q)
        if m and v and v.group(2 - 1) in names:
            f = orig / f"{m.group(1)}.py"
            if f.exists() and 1 <= int(m.group(2)) <= len(f.read_text(encoding="utf-8").splitlines()):
                good += 1
    check(good >= 5, f"5+ quirks, each with a real line of the original (file.py:LINE) and 'Verified by: <one of your tests>' (you have {good})",
          "write e.g.  Slash dates are day-first (util.py:18). Verified by: test_dates_are_day_first")

    # 4. the change
    ch = read("CHANGES.md")
    check(bool(ch.strip()) and PLACEHOLDER not in ch and sum(words(section(ch, s)) for s in ("What I changed and why", "What I left alone on purpose",
          "How I know nothing else changed", "What I improved on the way")) >= 60, "CHANGES.md is written (60+ words across its four sections)")
    changed = 0
    for f in orig.glob("*.py"):
        new = ROOT / "ledgerly" / f.name
        old_lines = f.read_text(encoding="utf-8").splitlines()
        new_lines = new.read_text(encoding="utf-8").splitlines() if new.exists() else []
        for d in difflib.unified_diff(old_lines, new_lines, lineterm="", n=0):
            if (d.startswith("-") and not d.startswith("---")):
                changed += 1
    check(changed <= 12, f"the smallest safe change: at most 12 of the original lines were altered or removed (you changed {changed})",
          "add new code next to the old; do not rewrite the old")
    check(docstrings(ROOT / "ledgerly") > docstrings(orig), "you left the code a little better (more docstrings than before)", "document what you learned, e.g. a docstring on a quirky function")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
