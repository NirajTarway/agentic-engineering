"""Check script for M05-03. Standard library only.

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

ROOT = Path(__file__).resolve().parent

# Protected: all tests and the task runner. The CSV and the generated file are NOT protected
# (the right fix changes the CSV and regenerates), but the generated file must match the CSV.
PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_money.py": "86d577167dc5c0d38762382fc799254285a6b507ff6894432c92e5e33f77f688",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "tasks.py": "1127f97bff1d568c9c454d8df62830482403e3262e9f4c7e2a8a8fd60350758b",
}

PLACEHOLDER = "(write here)"
SECTIONS = [("Commands", 8), ("Rules", 12), ("Never", 8)]
MAX_LINES = 80  # short enough to be read and kept true


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def float_uses(source: str) -> list[str]:
    """Where the code uses floating point: float literals, `/`, float(), round()."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["syntax error"]
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            found.append(f"float literal {node.value!r} (line {node.lineno})")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            found.append(f"true division `/` (line {node.lineno})")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "round"):
            found.append(f"{node.func.id}() (line {node.lineno})")
    return found


def stale_paths(text: str) -> list[str]:
    """Backticked tokens that look like repo paths (contain '/') but do not exist."""
    out = []
    for token in re.findall(r"`([^`\n]+)`", text):
        if "/" in token and " " not in token and not token.startswith(("http", "~", "-")) and not any(c in token for c in "*<>"):
            if not (ROOT / token.rstrip("/")).exists():
                out.append(token)
    return out


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "tasks.py", "test"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "tests pass (python tasks.py test)", "run `python tasks.py test` and read the first failure")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "tests and tasks.py unchanged", f"restore with git: {', '.join(bad)}" if bad else "")

    money = ROOT / "src/tally/money.py"
    if not money.exists():
        add(False, "src/tally/money.py exists", "the agent creates it from REQUEST.md")
    else:
        uses = float_uses(money.read_text(encoding="utf-8"))
        add(not uses, "money is integer arithmetic only (no floats in money.py)",
            "found: " + "; ".join(uses[:3]) + ". Use `//` and `%` on integer cents")

    gen = subprocess.run([sys.executable, "tasks.py", "gen", "--check"], cwd=ROOT, capture_output=True, text=True)
    add(gen.returncode == 0, "generated file matches data/currencies.csv",
        "someone edited the generated file by hand: restore it, change the CSV, then run `python tasks.py gen`")
    csv_text = (ROOT / "data/currencies.csv").read_text(encoding="utf-8") if (ROOT / "data/currencies.csv").exists() else ""
    add("JPY" in csv_text, "JPY was added in data/currencies.csv (the source of truth)", "add a JPY row to the CSV, then regenerate")

    agents = ROOT / "AGENTS.md"
    if not agents.exists():
        add(False, "AGENTS.md exists", "write AGENTS.md in the lab folder")
    else:
        text = agents.read_text(encoding="utf-8")
        add(True, "AGENTS.md exists")
        n_lines = len(text.splitlines())
        add(n_lines <= MAX_LINES, f"AGENTS.md is short ({n_lines} lines, max {MAX_LINES})", "cut it: keep only what the agent cannot guess")
        for heading, minimum in SECTIONS:
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"AGENTS.md: '{heading}' ({n} words, need {minimum})", f"add '## {heading}' with specific instructions")
        add("python tasks.py test" in text, "AGENTS.md gives the real test command", "write `python tasks.py test` exactly")
        add("cents" in text.lower() and "float" in text.lower(), "AGENTS.md states the money rule (integer cents, no floats)", "say money is whole cents and floats are not allowed")
        add("data/currencies.csv" in text and "python tasks.py gen" in text, "AGENTS.md says how generated files are changed",
            "name the source (`data/currencies.csv`) and the command (`python tasks.py gen`)")
        stale = stale_paths(text)
        add(not stale, "every file path in AGENTS.md exists", f"stale or wrong: {', '.join(stale)}")
        add(not re.search(r"sk-[A-Za-z0-9]{8,}|api[_-]?key\s*[:=]|password\s*[:=]", text, re.IGNORECASE), "no secrets in AGENTS.md", "remove them")

    claude = ROOT / "CLAUDE.md"
    if claude.exists():
        add("@AGENTS.md" in claude.read_text(encoding="utf-8"), "CLAUDE.md points to AGENTS.md (@AGENTS.md)", "keep tool files thin: one shared AGENTS.md")
    copilot = ROOT / ".github/copilot-instructions.md"
    if copilot.exists():
        add(len(copilot.read_text(encoding="utf-8").splitlines()) <= 15 and "AGENTS.md" in copilot.read_text(encoding="utf-8"),
            "copilot-instructions.md is a short pointer to AGENTS.md", "do not duplicate the rules")

    rerun = ROOT / "RERUN.md"
    if not rerun.exists():
        add(False, "RERUN.md exists", "copy RERUN.template.md to RERUN.md")
    else:
        rtext = rerun.read_text(encoding="utf-8")
        for heading in ("Before: what went wrong", "After: what changed", "What I would add next"):
            body = section(rtext, heading)
            n = words(body) if body is not None else 0
            add(n >= 20, f"RERUN.md: '{heading}' ({n} words, need 20)", "describe the two runs concretely")

    print("\nM05-03 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
