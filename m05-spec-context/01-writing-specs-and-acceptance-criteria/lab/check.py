"""Check script for M05-01. Standard library only.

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

PROTECTED = {
    "src/tally/__init__.py": "8cdb3af0e2fae3d67f4c453fd0e54afb353ebf0b0a4dc1e23168197e1d560dc4",
    "src/tally/balances.py": "53e970d1c345cb941ce368c5f679113c6c961a5bc2f7d0f3afe68f6af3c6b2a4",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "src/tally/shares.py": "d54e3065f4d479ba5d27300fb8d1729dbfbea70bbbc6aa1ed25570ce8a1bf8c0",
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "tests/test_reference.py": "88b2274bb5df99720493944f6bab706db74467f9bf4593f3de3c03377b93c69c",
}

PLACEHOLDER = "(write here)"
SPEC_SECTIONS = [("Goal", 8), ("Scope", 8), ("Non-goals", 5), ("Inputs and outputs", 10), ("Rules", 10), ("Edge cases", 10)]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def criteria(body: str) -> list[str]:
    """Numbered or bulleted items that are real (not the placeholder) and at least 6 words."""
    items = re.findall(r"^\s*(?:\d+[.)]|[-*])\s+(.+)$", body, flags=re.MULTILINE)
    return [i for i in items if PLACEHOLDER not in i and words(i) >= 6]


def given_when_then(items: list[str]) -> list[str]:
    return [i for i in items if all(re.search(rf"\b{w}\b", i, re.IGNORECASE) for w in ("given", "when", "then"))]


def real_tests(source: str) -> list[str]:
    """Names of test_ functions that contain at least one assert or pytest.raises."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            has_check = any(isinstance(n, ast.Assert) for n in ast.walk(node)) or any(
                isinstance(n, ast.Attribute) and n.attr == "raises" for n in ast.walk(node))
            if has_check:
                found.append(node.name)
    return found


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "all tests pass (yours and the reference tests)", "run `pytest`; read the first failure")
    missing = [r for r, d in PROTECTED.items() if not (ROOT / r).exists()]
    changed = [r for r, d in PROTECTED.items() if (ROOT / r).exists() and sha256(ROOT / r) != d]
    add(not missing and not changed, "existing code, tests and reference tests present and unchanged",
        "; ".join(filter(None, [f"missing: {', '.join(missing)} (at the end, copy holdout/test_reference.py into tests/)" if missing else "",
                               f"edited: {', '.join(changed)}" if changed else ""])))
    add((ROOT / "src/tally/settle.py").exists(), "src/tally/settle.py exists", "the agent creates it from your spec")

    spec = ROOT / "SPEC.md"
    if not spec.exists():
        add(False, "SPEC.md exists", "copy SPEC.template.md to SPEC.md and write it BEFORE asking for code")
    else:
        text = spec.read_text(encoding="utf-8")
        add(True, "SPEC.md exists")
        for heading, minimum in SPEC_SECTIONS:
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"SPEC.md: '{heading}' ({n} words, need {minimum})", f"fill in '## {heading}' with real sentences")
        body = section(text, "Acceptance criteria") or ""
        items = criteria(body)
        add(len(items) >= 6, f"SPEC.md: at least 6 acceptance criteria ({len(items)} found)", "list items of 6+ words, each checkable by a test")
        gwt = given_when_then(items)
        add(len(gwt) >= 4, f"SPEC.md: at least 4 criteria in Given/When/Then form ({len(gwt)} found)",
            "write them as: Given <situation>, when <action>, then <observable result>")

    mine = ROOT / "tests/test_my_spec.py"
    names = real_tests(mine.read_text(encoding="utf-8")) if mine.exists() else []
    add(len(names) >= 3, f"tests/test_my_spec.py has at least 3 real tests ({len(names)} found)",
        "copy MY_TESTS.template.py to tests/test_my_spec.py; each test needs an assert (or pytest.raises)")

    print("\nM05-01 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
