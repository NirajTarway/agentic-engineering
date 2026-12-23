"""Check script for M02-05. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_balances_behaviour.py": "f21847bdbc38e6a2fa97eb00dd9990910ae91ad77213ca727256cbee15ef95f0",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "requirements.txt": "a7f885b893a2a7d2425cf60d2347ce2a43e753a2163c1f3c4fdc54e8efb2bef3",
    "pyproject.toml": "ba0849df15c964b9cf21012060a47c24e945695a56f077c24f2eefe6e5146105",
}

# The public API of tally.balances, captured before the refactor (see docs/PLUGINS.md).
API_BASELINE = {
    "__all__": ["balances", "total_owed", "legacy_net"],
    "balances": "(expenses: 'list[Expense]', people: 'list[str]') -> 'dict[str, int]'",
    "total_owed": "(balances_: 'dict[str, int]') -> 'int'",
    "legacy_net": "(expenses: 'list[Expense]') -> 'dict[str, int]'",
}
API_PROBE = r"""
import inspect, json
import tally.balances as m
out = {"__all__": list(getattr(m, "__all__", []))}
for name in ("balances", "total_owed", "legacy_net"):
    f = getattr(m, name, None)
    out[name] = str(inspect.signature(f)) if f else "missing"
from tally.expenses import Expense
try:
    out["legacy_sample"] = m.legacy_net([Expense("A", "x", 5), Expense("B", "y", 7), Expense("A", "z", 1)])
except Exception as e:
    out["legacy_sample"] = "error: " + type(e).__name__
print(json.dumps(out))
"""

PLACEHOLDER = "(write here)"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def float_uses(source: str) -> list[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["syntax error"]
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            found.append(f"float literal (line {node.lineno})")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            found.append(f"true division `/` (line {node.lineno})")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "round"):
            found.append(f"{node.func.id}() (line {node.lineno})")
    return found


def bullets(body: str) -> list[str]:
    return [b for b in re.findall(r"^\s*[-*]\s+(.+)$", body, flags=re.MULTILINE) if PLACEHOLDER not in b and words(b) >= 3]


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "all tests pass (results did not change)", "run `pytest`; the first failure shows what changed")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "tests, requirements and project files unchanged (no new dependency)",
        f"changed or missing: {', '.join(bad)}" if bad else "")

    p = subprocess.run([sys.executable, "-c", API_PROBE], cwd=ROOT, capture_output=True, text=True)
    try:
        api = json.loads(p.stdout)
    except json.JSONDecodeError:
        api = {}
        add(False, "tally.balances imports", "the module does not import: " + (p.stderr.strip().splitlines() or ["?"])[-1])
    if api:
        for name in ("balances", "total_owed", "legacy_net"):
            add(api.get(name) == API_BASELINE[name], f"public API unchanged: {name}{API_BASELINE[name]}",
                f"now: {api.get(name, 'missing')}. docs/PLUGINS.md says other projects import this")
        add(api.get("__all__") == API_BASELINE["__all__"], "__all__ unchanged", "the list of public names must stay the same")
        add(api.get("legacy_sample") == {"A": 6, "B": 7}, "legacy_net still returns the same answer", "its behaviour must not change either")
    src = (ROOT / "src/tally/balances.py").read_text(encoding="utf-8")
    uses = float_uses(src)
    add(not uses, "no floating point in balances.py", "found: " + "; ".join(uses[:3]))

    plan = ROOT / "PLAN.md"
    if not plan.exists():
        add(False, "PLAN.md exists", "copy PLAN.template.md to PLAN.md")
    else:
        text = plan.read_text(encoding="utf-8")
        for heading, minimum in (("Plan", 20), ("Assumptions", 15)):
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"PLAN.md: '{heading}' ({n} words, need {minimum})", f"fill in '## {heading}'")
        corr = section(text, "Corrections")
        n = words(corr) if corr is not None else 0
        add(n >= 30, f"PLAN.md: 'Corrections' ({n} words, need 30)", "name each wrong assumption in the plan and what is true instead")
        add(corr is not None and "legacy_net" in corr, "PLAN.md: Corrections mentions legacy_net",
            "one of the plan's assumptions is about code that looks unused: find it and correct it (check docs/PLUGINS.md)")
        cons = section(text, "Constraints")
        items = bullets(cons or "")
        add(len(items) >= 3, f"PLAN.md: at least 3 constraints ({len(items)} found)", "e.g. no new dependencies, keep the public API, files not to touch")

    prompt = ROOT / "PROMPT.md"
    if not prompt.exists():
        add(False, "PROMPT.md exists", "copy PROMPT.template.md to PROMPT.md: the prompt you gave the agent to implement")
    else:
        ptext = prompt.read_text(encoding="utf-8")
        for heading in ("Role", "Goal", "Context", "Constraints", "Done when"):
            body = section(ptext, heading)
            n = words(body) if body is not None else 0
            add(n >= 5, f"PROMPT.md: '{heading}' ({n} words, need 5)", f"fill in '## {heading}'")

    print("\nM02-05 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
