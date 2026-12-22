"""Check script for M01-01. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Six clear-cut cases: one right answer. The other four are debatable: either
# answer passes, as long as the reason is real. (Yes, you can read this. The
# lesson is about your reasoning; the solutions discuss all ten.)
CLEAR = {1: "vibe", 2: "engineer", 3: "vibe", 4: "engineer", 6: "engineer", 8: "vibe"}
DEBATABLE = (5, 7, 9, 10)
MIN_REASON_WORDS = 6
PLACEHOLDER = "(write here)"

LINE = re.compile(r"^\s*T(\d{1,2})\s*[:.]\s*(vibe|engineer)\b[\s\u2014\u2013:-]*(.*)$", re.IGNORECASE)


def parse_decisions(text: str) -> dict[int, tuple[str, str]]:
    """Return {task number: (answer, reason)}. The last line for a task wins."""
    found: dict[int, tuple[str, str]] = {}
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            found[int(m.group(1))] = (m.group(2).lower(), m.group(3).strip())
    return found


def word_count(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def factor_section(text: str) -> str | None:
    m = re.search(r"^##\s+The one factor that decides it for me\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    results.append((proc.returncode == 0, "the lab's own tests pass", "run `pytest` (did you `pip install -r requirements.txt`?)"))

    path = ROOT / "DECISIONS.md"
    if not path.exists():
        results.append((False, "DECISIONS.md exists", "copy DECISIONS.template.md to DECISIONS.md"))
        text, found = "", {}
    else:
        results.append((True, "DECISIONS.md exists", ""))
        text = path.read_text(encoding="utf-8")
        found = parse_decisions(text)

    for n in range(1, 11):
        got = found.get(n)
        answered = got is not None and word_count(got[1]) >= MIN_REASON_WORDS
        results.append((answered, f"T{n} answered with a reason",
                        f"write `T{n}: vibe — <reason>` or `T{n}: engineer — <reason>`, reason at least {MIN_REASON_WORDS} words"))
        if n in CLEAR and got is not None:
            results.append((got[0] == CLEAR[n], f"T{n} matches the reference (clear-cut case)",
                            "re-read the task: what happens if this code is wrong? who is affected, and who will maintain it?"))

    body = factor_section(text)
    n = word_count(body) if body is not None else 0
    results.append((n >= 15, f'"The one factor that decides it for me" has at least 15 words ({n} found)',
                    "name the factor you used most (stakes, users, lifetime, ...) and why it outweighs the others"))

    print("\nM01-01 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
