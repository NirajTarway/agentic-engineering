"""Check script for M02-02. Standard library only.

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

# Existing tests are protected. You add NEW test files; you never edit these.
PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}

PLACEHOLDER = "(write here)"
FIELDS = ["Goal", "Depends on", "Files likely touched", "Done when", "Out of scope"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def parse_cards(text: str) -> dict[int, dict[str, str]]:
    """{task number: {field: value}} from '### Task N: title' blocks (asterisks ignored)."""
    cards: dict[int, dict[str, str]] = {}
    for block in re.split(r"^###\s+", text, flags=re.MULTILINE)[1:]:
        head, _, body = block.partition("\n")
        m = re.match(r"Task\s*(\d+)\b", head.strip(), flags=re.IGNORECASE)
        if not m:
            continue
        fields: dict[str, str] = {}
        for line in body.splitlines():
            line = line.replace("**", "").strip().lstrip("-* ").strip()
            for f in FIELDS:
                if line.lower().startswith(f.lower() + ":"):
                    fields[f] = line.split(":", 1)[1].strip()
        cards[int(m.group(1))] = fields
    return cards


def listed_files(value: str) -> list[str]:
    ticked = re.findall(r"`([^`]+)`", value)
    items = ticked if ticked else [p.strip() for p in value.split(",")]
    return [i.replace("\\", "/").strip().rstrip("/") for i in items if i.strip() and PLACEHOLDER not in i]


def inside(path: str, allowed: list[str]) -> bool:
    return any(path == a or path.startswith(a + "/") for a in allowed)


def depends_on(value: str) -> list[int]:
    return [int(n) for n in re.findall(r"Task\s*(\d+)", value, flags=re.IGNORECASE)]


def git(*args: str) -> tuple[int, str]:
    try:
        p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, ""
    return p.returncode, p.stdout.strip()


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "all tests pass", "run `pytest`; read the first failure")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "existing tests unchanged", f"restore with git: {', '.join(bad)}" if bad else "")

    tasks = ROOT / "TASKS.md"
    cards = parse_cards(tasks.read_text(encoding="utf-8")) if tasks.exists() else {}
    if not tasks.exists():
        add(False, "TASKS.md exists", "copy TASKS.template.md to TASKS.md and write your cards")
    add(4 <= len(cards) <= 7, f"4 to 7 task cards ({len(cards)} found)", "write between 4 and 7 cards headed `### Task N: title`")
    real = {n: c for n, c in cards.items()}
    for f, minimum in (("Goal", 5), ("Done when", 5), ("Out of scope", 3)):
        ok = bool(real) and all(words(c.get(f, "")) >= minimum for c in real.values())
        add(ok, f"every card has a '{f}' ({minimum}+ words)", f"add `- **{f}:** ...` to each card")
    ok = bool(real) and all(listed_files(c.get("Files likely touched", "")) for c in real.values())
    add(ok, "every card lists the files likely touched", "add `- **Files likely touched:** `src/...`, `tests/...``")
    order_ok = bool(real) and all(
        "Depends on" in c and all(d < n for d in depends_on(c["Depends on"])) for n, c in real.items())
    add(order_ok, "cards are in dependency order (nothing depends on a later task)", "fix `Depends on:`; put prerequisites first")

    rc, root_commit = git("rev-list", "--max-parents=0", "HEAD")
    if rc != 0 or not root_commit:
        add(False, "this lab folder is a git repository with a baseline commit", "`git init -b main`, then commit the starting files")
    else:
        _, listing = git("rev-list", "--reverse", f"{root_commit.splitlines()[0]}..HEAD")
        by_task: dict[int, list[str]] = {}
        for h in listing.split():
            _, subject = git("show", "-s", "--format=%s", h)
            m = re.match(r"Task\s*(\d+)\b", subject, flags=re.IGNORECASE)
            if m:
                by_task.setdefault(int(m.group(1)), []).append(h)
        for n in (1, 2):
            commits = by_task.get(n, [])
            add(len(commits) == 1, f"exactly one commit whose message starts 'Task {n}' ({len(commits)} found)",
                f"commit the agent's work for card {n} as one commit: `git commit -m \"Task {n}: ...\"`")
            if len(commits) == 1 and n in cards:
                _, names = git("diff-tree", "--no-commit-id", "--name-only", "-r", commits[0])
                changed = [x for x in names.splitlines() if x]
                allowed = listed_files(cards[n].get("Files likely touched", ""))
                outside = [c for c in changed if not inside(c, allowed)]
                add(bool(changed) and not outside, f"Task {n} commit stays inside its card's files",
                    f"outside the card: {', '.join(outside)}; either the agent drifted (revert it) or the card was incomplete (fix the card)" if outside else "the commit is empty")
                add(any(c.startswith("tests/") for c in changed), f"Task {n} commit includes a test", "each task ships with its own test")
            elif n not in cards:
                add(False, f"card for Task {n} exists", "write the card before the work")

    print("\nM02-02 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
