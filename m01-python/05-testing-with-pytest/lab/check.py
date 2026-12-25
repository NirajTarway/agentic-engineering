"""Check script for M01-05. Standard library only (pytest must be installed).

Run from the lab folder:  python check.py
It runs YOUR tests against the real code (they must pass) and against five broken copies, "mutants" (each must fail).
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
PROTECTED = {
    "src/tallysplit/splitter.py": "eeb5395eab39bdef083b1b7813027b78625630d519844c395638b45a6b37c46e",
    "src/tallysplit/cli.py": "c1ef9fbe969637cebad4fcb247660c625a7b51f9f4e13215a28fc45bf60f45b3",
}
MUTANTS = sorted((ROOT / "mutants").glob("m*.py"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def pytest_in(folder: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x"],
                          cwd=folder, capture_output=True, text=True, timeout=300)


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    add(all((ROOT / r).exists() and sha256(ROOT / r) == d for r, d in PROTECTED.items()),
        "the code under test (src/) is unchanged: you test it, you do not fix it", "restore src/ from the original lab")

    full = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=ROOT, capture_output=True, text=True)
    last = (full.stdout.strip().splitlines() or ["(no output)"])[-1]
    m = re.search(r"(\d+) passed", last)
    count = int(m.group(1)) if m else 0
    add(full.returncode == 0, "your tests pass on the real code", last)
    add(count >= 12, "you have 12 or more tests", f"found {count}")

    used = {"parametrize": False, "fixture": False, "raises": False, "tmp_path": False}
    for path in (ROOT / "tests").glob("test_*.py"):
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text)
        for n in ast.walk(tree):
            if isinstance(n, ast.Attribute) and n.attr == "parametrize": used["parametrize"] = True
            if isinstance(n, ast.Attribute) and n.attr == "fixture": used["fixture"] = True
            if isinstance(n, ast.Attribute) and n.attr == "raises": used["raises"] = True
            if isinstance(n, ast.arg) and n.arg == "tmp_path": used["tmp_path"] = True
    for key, hint in (("parametrize", "use @pytest.mark.parametrize for a table of cases"),
                      ("fixture", "use a @pytest.fixture for shared setup"),
                      ("raises", "use `with pytest.raises(ValueError):` for bad input"),
                      ("tmp_path", "use the tmp_path fixture to write a real file for the CLI")):
        add(used[key], f"your tests use {key}", hint)

    tmp_root = Path(tempfile.mkdtemp(prefix="m0105_"))
    try:
        for mutant in MUTANTS:
            work = tmp_root / mutant.stem
            shutil.copytree(ROOT / "src", work / "src", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(ROOT / "tests", work / "tests", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copy(ROOT / "pyproject.toml", work / "pyproject.toml")
            shutil.copy(mutant, work / "src" / "tallysplit" / "splitter.py")
            res = pytest_in(work)
            doc = mutant.read_text(encoding="utf-8").splitlines()[0]
            add(res.returncode != 0, f"your tests catch mutant {mutant.stem.split('_')[0]}",
                doc.replace('"""', "") + ". Write a test that fails on this change and passes on the real code")
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    notes = ROOT / "TEST_NOTES.md"
    if not notes.exists():
        for n in ("TEST_NOTES.md exists", "TEST_NOTES.md: the hardest mutant", "TEST_NOTES.md: a test I rejected or fixed",
                  "TEST_NOTES.md: what my tests cannot tell me"):
            add(False, n, "copy TEST_NOTES.template.md to TEST_NOTES.md" if n.endswith("exists") else "")
    else:
        t = notes.read_text(encoding="utf-8")
        add(True, "TEST_NOTES.md exists")
        h = section(t, "The hardest mutant") or ""
        add(words(h) >= 20 and re.search(r"\bm[1-5]\b", h) is not None, "TEST_NOTES.md: the hardest mutant (names m1 to m5, 20+ words)",
            "name the mutant (for example m3) and the test that finally killed it")
        r = section(t, "A test I rejected or fixed") or ""
        add(words(r) >= 15, "TEST_NOTES.md: a test I rejected or fixed (15+ words)", "describe one weak or wrong test (yours or an agent's) and what you did")
        c = section(t, "What my tests cannot tell me") or ""
        add(words(c) >= 15, "TEST_NOTES.md: what my tests cannot tell me (15+ words)", "name something the tests do not prove")

    print("\nM01-05 check\n" + "-" * 40)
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
