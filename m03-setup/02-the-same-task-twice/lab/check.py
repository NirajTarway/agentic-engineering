"""Check script for M03-02. Standard library only.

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

# SHA-256 of each protected file (line endings normalised). The existing
# Tally code and ALL tests are protected: you may add shares.py and your own
# test files, but you may not edit or weaken what is here.
PROTECTED = {
    "src/tally/__init__.py": "8cdb3af0e2fae3d67f4c453fd0e54afb353ebf0b0a4dc1e23168197e1d560dc4",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares_basic.py": "4d245fa1cecede0c9d32d83a7a42e9b19e4f72d570c6ab7dfd10cb3066a049b6",
    "tests/test_edge_cases.py": "488c268491a524844b6082cf72b2eb33e6f1a7ed44bde8d550e4085b5ce523fc",
}

PLACEHOLDER = "(write here)"
SPEC_HEADINGS = ["Goal", "Acceptance criteria", "Out of scope"]
COMPARE_ROWS = ["Prompt", "Files changed", "Diff size", "Edge tests passed", "Minutes spent", "How sure am I"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def check_spec(results: list) -> None:
    path = ROOT / "SPEC.md"
    if not path.exists():
        results.append((False, "SPEC.md exists", "copy SPEC.template.md to SPEC.md and write it BEFORE round 2"))
        return
    results.append((True, "SPEC.md exists", ""))
    text = path.read_text(encoding="utf-8")
    for h in SPEC_HEADINGS:
        body = section(text, h)
        results.append((body is not None and words(body) >= 3, f'SPEC.md: "{h}" filled in',
                        f'add "## {h}" with a few words under it'))
    body = section(text, "Acceptance criteria") or ""
    items = [ln for ln in body.splitlines() if re.match(r"\s*(\d+[.)]|[-*])\s+\S", ln) and PLACEHOLDER not in ln]
    long_items = [ln for ln in items if words(ln) >= 5]
    results.append((len(long_items) >= 3, f"SPEC.md: at least 3 real acceptance criteria ({len(long_items)} found)",
                    "each criterion is a list item of 5+ words that someone could check with a test"))


def check_compare(results: list) -> None:
    path = ROOT / "COMPARE.md"
    if not path.exists():
        results.append((False, "COMPARE.md exists", "copy COMPARE.template.md to COMPARE.md and fill the table"))
        return
    results.append((True, "COMPARE.md exists", ""))
    text = path.read_text(encoding="utf-8")
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in text.splitlines() if ln.strip().startswith("|")]
    for label in COMPARE_ROWS:
        row = next((r for r in rows if r and r[0].lower().startswith(label.lower())), None)
        ok = row is not None and len(row) >= 3 and all(c and PLACEHOLDER not in c for c in row[1:3])
        results.append((ok, f'COMPARE.md: row "{label}" filled for both rounds',
                        f'add a table row starting with "{label}" and a value in each round column'))
    body = section(text, "What I learned")
    n = words(body) if body is not None else 0
    results.append((n >= 30, f'COMPARE.md: "What I learned" has at least 30 words ({n} found)',
                    "write a few honest sentences: when did the quick way work, and how did you know?"))


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    results.append((proc.returncode == 0, "all tests pass (including the edge cases)",
                    "run `pytest`; copy the edge tests from the holdout folder into tests/ if you have not yet"))

    missing = [rel for rel, d in PROTECTED.items() if not (ROOT / rel).exists()]
    changed = [rel for rel, d in PROTECTED.items() if (ROOT / rel).exists() and sha256(ROOT / rel) != d]
    results.append((not missing and not changed, "existing code and tests present and unchanged",
                    "; ".join(filter(None, [
                        f"missing: {', '.join(missing)}" if missing else "",
                        f"edited: {', '.join(changed)} (`git restore` them)" if changed else ""]))))

    results.append(((ROOT / "src/tally/shares.py").exists(), "src/tally/shares.py exists",
                    "round 1 and 2 should both create split_by_shares in src/tally/shares.py"))

    check_spec(results)
    check_compare(results)

    print("\nM03-02 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
