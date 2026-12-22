"""Check script for M01-02. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# SHA-256 of protected files (line endings normalised): the existing code and
# ALL tests, including the team's tests/test_export.py. Add; do not edit.
PROTECTED = {
    "src/tally/__init__.py": "faacbaefcaf8ef0b416c6d5da8af86467be945c5899c7f5a1e20c7f6588fd8ed",
    "src/tally/balances.py": "53e970d1c345cb941ce368c5f679113c6c961a5bc2f7d0f3afe68f6af3c6b2a4",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "src/tally/shares.py": "d54e3065f4d479ba5d27300fb8d1729dbfbea70bbbc6aa1ed25570ce8a1bf8c0",
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_export.py": "00bf4f1b3e3f80e768ae74b135d37b31a84fb33de00b1a380a95ed2ca756e5f9",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}

PLACEHOLDER = "(write here)"
MIN = 8  # words per section: real sentences, not a bare heading

# One artifact per phase: file -> [(heading, minimum words)]
DOCS = {
    "docs/01-spec.md": [("Goal", MIN), ("Acceptance criteria", MIN), ("Out of scope", 4)],
    "docs/02-context.md": [("What the agent needs to know", MIN), ("What I leave out, and why", MIN)],
    "docs/03-design.md": [("Approach", MIN), ("Alternatives considered", MIN), ("Risks", MIN)],
    "docs/04-implementation.md": [("Prompt I gave the agent", MIN), ("What the agent changed", MIN)],
    "docs/05-verification.md": [("Checks I ran", MIN), ("Result", MIN), ("What I did not check", MIN)],
    "docs/06-review.md": [("Reasons", MIN)],
    "docs/07-release.md": [("Release note", MIN), ("How to undo it", MIN)],
}
PHASE_ROWS = ["1", "2", "3", "4", "5", "6", "7"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def table_rows(text: str) -> list[list[str]]:
    return [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in text.splitlines() if ln.strip().startswith("|")]


def verdict(text: str) -> str | None:
    m = re.search(r"^\s*Verdict:\s*(ship|block)\b", text, flags=re.IGNORECASE | re.MULTILINE)
    return m.group(1).lower() if m else None


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "all tests pass", "run `pytest`; the export tests need src/tally/export.py")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "existing code and tests unchanged", f"restore: {', '.join(bad)}" if bad else "")
    add((ROOT / "src/tally/export.py").exists(), "src/tally/export.py exists", "phase 4: the agent creates it")

    for rel, sections in DOCS.items():
        path = ROOT / rel
        if not path.exists():
            add(False, f"{rel} exists", f"copy templates/{path.name} to docs/ and fill it in")
            continue
        text = path.read_text(encoding="utf-8")
        for heading, minimum in sections:
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"{rel}: '{heading}' ({n} words, need {minimum})", f"fill in '## {heading}' with full sentences")
        if rel.endswith("01-spec.md"):
            body = section(text, "Acceptance criteria") or ""
            items = [l for l in body.splitlines() if re.match(r"\s*(\d+[.)]|[-*])\s+\S", l) and PLACEHOLDER not in l and words(l) >= 5]
            add(len(items) >= 3, f"{rel}: at least 3 real acceptance criteria ({len(items)} found)", "list items of 5+ words, each testable")
        if rel.endswith("06-review.md"):
            add(verdict(text) in ("ship", "block"), f"{rel}: has 'Verdict: ship' or 'Verdict: block'", "write the verdict line: it is your decision")

    phases = ROOT / "PHASES.md"
    if not phases.exists():
        add(False, "PHASES.md exists", "copy PHASES.template.md to PHASES.md and fill all seven rows")
    else:
        rows = table_rows(phases.read_text(encoding="utf-8"))
        for n in PHASE_ROWS:
            row = next((r for r in rows if r and r[0].startswith(n + " ")), None)
            ok = row is not None and len(row) >= 4 and all(c and PLACEHOLDER not in c and words(c) >= 2 for c in row[1:4])
            add(ok, f"PHASES.md: row {n} complete", f"row {n} needs the human's part, the agent's part and the artifact (2+ words each)")

    print("\nM01-02 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
