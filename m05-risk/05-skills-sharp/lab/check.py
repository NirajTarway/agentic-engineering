"""Check script for M05-05. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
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
TEST_HASH = "31a99a25d0a671e2d33963400690dc22b1a6d6ac4d0b9b3a8737373c807931be"
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def main() -> int:
    tp = ROOT / "tests" / "test_negative_money.py"
    h = hashlib.sha256(tp.read_bytes().replace(b"\r\n", b"\n")).hexdigest() if tp.exists() else ""
    check(h == TEST_HASH, "the kata's tests are unchanged", "fix the code, not the tests")
    t = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"),
                        "--rootdir", str(ROOT), "tests"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    check(t.returncode == 0, "all tests pass", (t.stdout.strip().splitlines() or [""])[-1])

    probe = (
        "import sys; sys.path.insert(0, 'src')\n"
        "from tally.cli import cents_to_dollars as f\n"
        "cases = {-2: '-0.02', -101: '-1.01', -50: '-0.50', -123456789: '-1234567.89', 10**9: '10000000.00', 7: '0.07'}\n"
        "bad = {k: f(k) for k, v in cases.items() if f(k) != v}\n"
        "print('BAD', bad)\n"
    )
    p = subprocess.run([sys.executable, "-c", probe], cwd=ROOT, capture_output=True, text=True, timeout=60)
    check("BAD {}" in p.stdout, "the fix also works for amounts the tests do not list", p.stdout.strip() or p.stderr.strip()[-200:])
    src = (ROOT / "src" / "tally" / "cli.py").read_text(encoding="utf-8")
    uses_float = False
    try:
        for n in ast.walk(ast.parse(src)):
            if isinstance(n, ast.FunctionDef) and n.name == "cents_to_dollars":
                uses_float = any(isinstance(c, ast.Constant) and isinstance(c.value, float) for c in ast.walk(n)) or \
                    any(isinstance(c, ast.BinOp) and isinstance(c.op, ast.Div) for c in ast.walk(n)) or \
                    any(isinstance(c, ast.Name) and c.id == "float" for c in ast.walk(n))
    except SyntaxError:
        uses_float = True
    check(not uses_float, "money stays in whole cents (no floats or true division in cents_to_dollars)", "integers only: that is a Tally rule")

    lp = ROOT / "LEARNING_LOG.md"
    text = lp.read_text(encoding="utf-8") if lp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "LEARNING_LOG.md exists with no placeholders left",
          "copy LEARNING_LOG.template.md to LEARNING_LOG.md and fill it in")
    check(words(section(text, "Prediction")) >= 15, "'Prediction' is written (15+ words)", "write it before you look")
    trail = section(text, "Debugging trail")
    check(words(trail) >= 30 and re.search(r"pdb|debugger|breakpoint|print|step|watch|inspect", trail, re.I) is not None,
          "'Debugging trail' is 30+ words and mentions how you looked inside (debugger, breakpoint or print)")
    check(words(section(text, "Root cause")) >= 15 and re.search(r"//|%|floor|modulo|remainder|round", section(text, "Root cause"), re.I) is not None,
          "'Root cause' (15+ words) names the real reason (floor division or remainder of a negative number)")
    check(words(section(text, "My fix")) >= 15 and "cents_to_dollars" in section(text, "My fix"), "'My fix' (15+ words) names cents_to_dollars")
    ac = section(text, "Agent comparison")
    check(words(ac) >= 10 and (re.search(r"no agent used", ac, re.I) is not None or words(ac) >= 25),
          "'Agent comparison' compares fixes (25+ words) or says 'no agent used' with what you would check")
    check(words(section(text, "Explain it back")) >= 25, "'Explain it back' is in your own words (25+ words)")
    check(words(section(text, "Next week's kata")) >= 10, "'Next week's kata' is concrete (10+ words)")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
