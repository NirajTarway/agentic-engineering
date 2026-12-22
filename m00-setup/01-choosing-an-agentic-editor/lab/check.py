"""Check script for M00-01. Standard library only.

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

# SHA-256 of each protected file (line endings normalised). In this lab the
# agent explains the code; it must not change it.
PROTECTED = {
    "src/tally/__init__.py": "faacbaefcaf8ef0b416c6d5da8af86467be945c5899c7f5a1e20c7f6588fd8ed",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
}

HEADINGS = ["What the project does", "How to run it", "One thing I'd change"]
MIN_WORDS = 15  # per section: forces real sentences, not a bare heading
TEMPLATE_MARKER = "(write here)"


def sha256(path: Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def section_words(text: str, heading: str) -> int | None:
    """Words under '## heading' up to the next '## ' heading; None if missing."""
    pattern = rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)"
    m = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    if not m:
        return None
    body = m.group(1).replace(TEMPLATE_MARKER, "")
    return len(re.findall(r"\w+", body))


def main() -> int:
    # Windows consoles may default to a legacy encoding that cannot print ✔/✘.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []

    # 1. Tests pass.
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    results.append((proc.returncode == 0, "tests pass",
                    "run `pytest` and read the first failure; did you install with `pip install -r requirements.txt`?"))

    # 2. Protected files unchanged.
    changed = [rel for rel, digest in PROTECTED.items()
               if not (ROOT / rel).exists() or sha256(ROOT / rel) != digest]
    results.append((not changed, "code and tests unchanged",
                    f"this lab is read-only for code; restore with `git restore {' '.join(changed)}`" if changed else ""))

    # 3. EXPLAIN.md exists with the three headings, each with real content.
    explain = ROOT / "EXPLAIN.md"
    if not explain.exists():
        results.append((False, "EXPLAIN.md exists", "create EXPLAIN.md (copy EXPLAIN.template.md) and write it in your own words"))
    else:
        results.append((True, "EXPLAIN.md exists", ""))
        text = explain.read_text(encoding="utf-8")
        for h in HEADINGS:
            n = section_words(text, h)
            if n is None:
                results.append((False, f'heading "{h}"', f'add a line "## {h}"'))
            else:
                results.append((n >= MIN_WORDS, f'"{h}" has at least {MIN_WORDS} words ({n} found)',
                                "write a few full sentences under this heading"))

    print("\nM00-01 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
