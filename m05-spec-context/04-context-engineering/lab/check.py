"""Check script for M05-04. Standard library only.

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

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_report.py": "f28fa2978950571553e88a3e1155f79364bdb50da8bbfd862c10a94b563fe7a1",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}

PLACEHOLDER = "(write here)"
ROWS = ["Context given", "Approx. size of context", "Files changed", "Where it fixed the bug", "Tests pass first try", "Time or number of steps"]
RUNS = [("a", "Run A"), ("b", "Run B"), ("c", "Run C")]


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


def patch_files(text: str) -> int:
    return len(re.findall(r"^diff --git ", text, flags=re.MULTILINE))


def first_int(cell: str) -> int | None:
    m = re.search(r"\d+", cell)
    return int(m.group()) if m else None


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "tests pass for the fix you kept", "keep one run's fix in the working tree, then `pytest`")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "tests unchanged", f"restore with git: {', '.join(bad)}" if bad else "")

    counts: dict[str, int] = {}
    for key, label in RUNS:
        p = ROOT / "runs" / f"{key}.patch"
        n = patch_files(p.read_text(encoding="utf-8", errors="replace")) if p.exists() else 0
        counts[key] = n
        add(n >= 1, f"runs/{key}.patch saved ({n} file(s) changed)", f"after {label}: `git diff --output=runs/{key}.patch`, then reset")

    ctx = ROOT / "CONTEXT.md"
    if not ctx.exists():
        add(False, "CONTEXT.md exists", "copy CONTEXT.template.md to CONTEXT.md")
    else:
        text = ctx.read_text(encoding="utf-8")
        rows = table_rows(text)
        for label in ROWS:
            row = next((r for r in rows if r and r[0].lower().startswith(label.lower())), None)
            ok = row is not None and len(row) >= 4 and all(c and PLACEHOLDER not in c for c in row[1:4])
            add(ok, f"CONTEXT.md: row '{label}' filled for all three runs", f"add a row starting '{label}' with a value for each run")
        files_row = next((r for r in rows if r and r[0].lower().startswith("files changed")), None)
        if files_row and len(files_row) >= 4:
            claimed = [first_int(c) for c in files_row[1:4]]
            actual = [counts["a"], counts["b"], counts["c"]]
            add(claimed == actual, f"'Files changed' matches your patches (table {claimed}, patches {actual})",
                "count the `diff --git` lines in each patch")
        ok_yn = False
        row = next((r for r in rows if r and r[0].lower().startswith("tests pass first try")), None)
        if row and len(row) >= 4:
            ok_yn = all(re.match(r"(yes|no)\b", c, re.IGNORECASE) for c in row[1:4])
        add(ok_yn, "'Tests pass first try' answers yes or no for each run", "start each cell with yes or no")
        for heading in ("Differences", "What I would do next time"):
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= 30, f"CONTEXT.md: '{heading}' ({n} words, need 30)", "explain *why* the runs differed, using what you saw")

    hand = ROOT / "HANDOFF.md"
    if not hand.exists():
        add(False, "HANDOFF.md exists", "copy HANDOFF.template.md to HANDOFF.md and write the note a fresh session would need")
    else:
        htext = hand.read_text(encoding="utf-8")
        add(len(htext.splitlines()) <= 25, "HANDOFF.md is short (25 lines or fewer)", "a hand-off is a summary, not a transcript")
        for heading in ("Done", "Next", "Gotchas"):
            body = section(htext, heading)
            n = words(body) if body is not None else 0
            add(n >= 6, f"HANDOFF.md: '{heading}' ({n} words, need 6)", f"add '## {heading}'")

    print("\nM05-04 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
