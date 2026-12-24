"""Check script for M05-03. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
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
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def pytest(*paths: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"),
                           "--rootdir", str(ROOT), *paths], cwd=ROOT, capture_output=True, text=True, timeout=300)


def main() -> int:
    # ---- REVIEW.md
    rp = ROOT / "REVIEW.md"
    text = rp.read_text(encoding="utf-8") if rp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "REVIEW.md exists with no placeholders left",
          "copy REVIEW.template.md to REVIEW.md and fill it in")
    check(re.search(r"verdict:\s*\**\s*request changes", text, re.I) is not None, "the verdict is 'request changes'",
          "a pull request with these problems must not be approved")
    findings = [section(text, f"Finding {i}") for i in (1, 2, 3)]
    joined = "\n".join(findings)
    check(all(words(f) >= 25 for f in findings), "three findings, each written out (25+ words)", "say where, what, how you know, and the fix")
    check(re.search(r"colourama", joined, re.I) and re.search(r"look-?alike|typo-?squat|colorama|misspell|not needed|unnecessary|does not exist|unknown|unvetted", joined, re.I),
          "a finding catches the look-alike dependency (colourama)", "is the package real? does the name resemble another? do we need it?")
    check(re.search(r"QUOTE_SMART", joined) and re.search(r"does not exist|doesn.t exist|non-?existent|invented|hallucinat|AttributeError|no such", joined, re.I),
          "a finding catches the invented option (csv.QUOTE_SMART)", "look the constant up in the csv documentation, or run the function")
    check(re.search(r"shares\.py", joined) and re.search(r"tie|remainder|leftover|rounding|last name|order", joined, re.I)
          and re.search(r"silent|unrelated|scope|outside|behaviou?r|not mentioned|undocumented", joined, re.I),
          "a finding catches the silent rounding change in shares.py", "who gets the leftover cent now? was it in the task?")
    q = section(text, "Questions for the author")
    check(len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+\S", q, re.M)) >= 3 and re.search(r"licen[sc]e|origin|copied|provenance|source", q, re.I),
          "three or more questions, one about licences or where code came from", "bullet or number each question")
    check(words(section(text, "What I checked and could not check")) >= 20 and re.search(r"could not|couldn.t|did not|didn.t|not verified|unable", section(text, "What I checked and could not check"), re.I),
          "'What I checked and could not check' is honest (20+ words, names a limit)", "say what you ran and what you did not verify")

    # ---- the fixed code
    src = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "src").rglob("*.py"))
    reqs = "\n".join(p.read_text(encoding="utf-8") for p in ROOT.glob("requirements*.txt")) + (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    check("colourama" not in src and "colourama" not in reqs and not (ROOT / "vendor" / "colourama").exists(),
          "the look-alike dependency is gone (no import, no requirement, no vendor stub)", "remove all three places")
    check("QUOTE_SMART" not in src, "the invented option is gone from src/", "use a constant that exists in the csv module")
    t = pytest("tests", "acceptance")
    check(t.returncode == 0, "pytest tests acceptance passes (rounding behaviour restored, export really writes a file)",
          (t.stdout.strip().splitlines() or [""])[-1])
    # the author's test only checked callable(...); yours must call it
    called = False
    tp = ROOT / "tests" / "test_export.py"
    if tp.exists():
        try:
            for n in ast.walk(ast.parse(tp.read_text(encoding="utf-8"))):
                if isinstance(n, ast.FunctionDef) and n.name.startswith("test"):
                    for c in ast.walk(n):
                        if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "export_csv":
                            called = True
        except SyntaxError:
            pass
    check(called, "tests/test_export.py calls export_csv (the original test only checked that it exists)",
          "a test that never runs the code would have passed with the invented option too")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
