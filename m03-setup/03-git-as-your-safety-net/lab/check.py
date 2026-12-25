"""Check script for M03-03. Standard library only.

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

# SHA-256 of each protected file (line endings normalised): the tests, and the
# script that simulates the agent. You may not weaken the tests to get green.
PROTECTED = {
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "scripts/apply_bad_change.py": "09a5ef1a24c720f9b05b71e367f26d8328b9cc90af8789cbaaefaee12481c4eb",
}

PLACEHOLDER = "(write here)"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8").replace("\r\n", "\n") if p.exists() else ""


def git(*args: str) -> tuple[int, str]:
    try:
        p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, ""
    return p.returncode, p.stdout.strip()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "tests pass", "run `pytest`: the agent's behaviour changes must be gone")

    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "tests and the agent script unchanged", f"restore with git: {', '.join(bad)}" if bad else "")

    # What the code looks like now: keep the formatting, lose the behaviour changes.
    exp, cli = read("src/tally/expenses.py"), read("src/tally/cli.py")
    add("def add_expense(\n    expenses: list[Expense]," in exp, "kept: wrapped add_expense signature (expenses.py)",
        "the wrapped line is missing: run scripts/apply_bad_change.py, then keep this formatting-only hunk")
    add('parser.add_argument(\n        "--file",' in cli, "kept: wrapped --file argument (cli.py)",
        "the wrapped line is missing: run scripts/apply_bad_change.py, then keep this formatting-only hunk")
    add("if amount_cents <= 0:" in exp, "reverted: zero amounts are rejected again (expenses.py)",
        "change `amount_cents < 0` back to `amount_cents <= 0`")
    add("            return 2\n" in cli, "reverted: bad input exits with code 2 again (cli.py)",
        "change `return 1` back to `return 2` in the error branch")

    # Git habits.
    rc, inside = git("rev-parse", "--is-inside-work-tree")
    if rc != 0 or inside != "true" or not (ROOT / ".git").exists():
        add(False, "this lab folder is its own git repository",
            "copy lab/ outside the course repo, then run `git init` and commit a baseline on main")
    else:
        _, branch = git("branch", "--show-current")
        base = next((b for b in ("main", "master") if git("rev-parse", "--verify", b)[0] == 0), None)
        add(branch not in ("", "main", "master"), f"work is on a task branch (now on '{branch or 'detached HEAD'}')",
            "create one with `git switch -c tidy-up` before the agent step")
        if base and branch not in ("", base):
            _, n = git("rev-list", "--count", f"{base}..HEAD")
            add(n.isdigit() and int(n) >= 2, f"at least 2 commits on the task branch ({n} found)",
                "commit the agent's raw change as a checkpoint, then commit your fix separately")
            _, raw = git("log", "-S", "amount_cents < 0", "--format=%h", f"{base}..HEAD")
            add(bool(raw), "a checkpoint commit holds the agent's raw change",
                "commit right after the agent step, before you start undoing anything")
        else:
            add(False, "at least 2 commits on the task branch", "make a baseline commit on main, then work on a branch")
            add(False, "a checkpoint commit holds the agent's raw change", "see the lab, step 6")
        _, dirty = git("status", "--porcelain")
        add(dirty == "", "everything is committed (clean working tree)", "`git status` shows what is left; commit or restore it")
        _, stash = git("stash", "list")
        add(stash == "", "no forgotten stash (your notes were popped back)", "run `git stash pop`, then commit NOTES.md")

    notes = read("NOTES.md")
    add(words(notes) >= 12 and "(write at least" not in notes, "NOTES.md (your own uncommitted notes) survived",
        "write NOTES.md before the agent step, stash it, and pop it afterwards")

    review = read("REVIEW.md")
    add(bool(review), "REVIEW.md exists", "copy REVIEW.template.md to REVIEW.md")
    for h in ("Kept", "Reverted", "How I know"):
        body = section(review, h)
        n = words(body) if body is not None else 0
        add(n >= 15, f'REVIEW.md: "{h}" has at least 15 words ({n} found)', f'add "## {h}" with full sentences')

    print("\nM03-03 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
