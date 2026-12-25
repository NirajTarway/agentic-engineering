"""Check script for M06-07. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import setup_pr  # noqa: E402

PLACEHOLDER = "(write here)"

# Per seeded problem: a pattern for the learner's words (the location also counts).
KEYWORDS = {
    "boundary": r"end|inclusive|exclusive|boundary|<=|off.by.one|next month|range",
    "shell": r"shell|injection|subprocess|command|untrusted|quote",
    "swallow": r"swallow|except|silent|hides?|ignore[sd]? error|returns? true|always true|pass\b",
    "dependency": r"pandas|dependenc|requirement|unneeded|unnecessary|not needed|heavy",
    "weak_test": r"not none|meaningless|weak|always passes?|asserts? nothing|useless|trivial|does not check|doesn.t check",
}
TITLES = {
    "boundary": "the date range includes its end date (a boundary bug)",
    "shell": "the shell command is built from a file name (injection)",
    "swallow": "export swallows errors and still reports success",
    "dependency": "a new heavy dependency, although the description says none",
    "weak_test": "a test that can never fail",
}


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def finding_rows(text: str) -> list[str]:
    rows = []
    for line in section(text, "Findings").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or set("".join(cells)) <= set("-: ") or cells[0].lower().startswith("where"):
            continue
        if any(PLACEHOLDER in c or not c for c in cells):
            continue
        rows.append(line)
    return rows


def row_matches(row: str, key: str) -> bool:
    rel, line = setup_pr.problem_lines()[key]
    base = rel.split("/")[-1]
    if base.lower() not in row.lower():
        return False
    near = any(abs(int(n) - line) <= 2 for n in re.findall(base.replace(".", r"\.") + r":(\d+)", row, re.I))
    return near or bool(re.search(KEYWORDS[key], row, re.I))


def assign(rows: list[str]) -> dict[str, bool]:
    """Match problems to DISTINCT rows (one row cannot count for two problems)."""
    keys = list(setup_pr.PROBLEMS)
    can = {k: [i for i, r in enumerate(rows) if row_matches(r, k)] for k in keys}
    owner: dict[int, str] = {}

    def place(k: str, seen: set[int]) -> bool:
        for i in can[k]:
            if i in seen:
                continue
            seen.add(i)
            if i not in owner or place(owner[i], seen):
                owner[i] = k
                return True
        return False

    matched = {k: place(k, set()) for k in keys}
    return {k: any(v == k for v in owner.values()) for k in keys} if matched else {}


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    review = ROOT / "review"
    check(review.is_dir(), "review/ exists", "Run `python setup_pr.py` first.")
    if review.is_dir():
        r = subprocess.run(["git", "branch", "--list", "agent/report-export"], cwd=review, capture_output=True, text=True)
        check("agent/report-export" in r.stdout, "review/ has the agent's branch", "Rebuild with setup_pr.py.")

    rv = ROOT / "REVIEW.md"
    text = rv.read_text(encoding="utf-8") if rv.exists() else ""
    check(bool(text), "REVIEW.md exists", "Copy REVIEW.template.md to REVIEW.md.")
    check(words(section(text, "What this change does (my own words)")) >= 25,
          "REVIEW.md: the change is summarised in your own words (25+ words)",
          "Say what the code does, not what the description claims.")
    ran = section(text, "What I ran")
    check(words(ran) >= 15 and bool(re.search(r"pytest|git diff|git log|python", ran, re.I)),
          "REVIEW.md: says what you ran (15+ words, names a command)", "Name the commands and what you saw.")
    ticked = len(re.findall(r"^\s*-\s*\[[xX]\]", section(text, "Checklist"), re.M))
    check(ticked >= 7, f"REVIEW.md: at least 7 checklist items ticked (found {ticked})",
          "Only tick what you really did; do the rest first.")

    rows = finding_rows(text)
    check(len(rows) >= 4, f"REVIEW.md: at least 4 findings listed (found {len(rows)})",
          "One row per problem: where, what, how serious.")
    found = assign(rows)
    n = sum(found.values())
    for k, ok in found.items():
        results.append((ok, f"Finding: {TITLES[k]}",
                        "Not in your list (name the file and line, and say what is wrong)." if not ok else ""))
    check(n >= 4, f"You found at least 4 of the 5 seeded problems (found {n})",
          "Read the diff again, file by file: `git diff main...agent/report-export`.")

    verdict = section(text, "Verdict")
    check(bool(re.search(r"request(ed)? changes|reject", verdict, re.I)) and words(verdict) >= 12,
          "REVIEW.md: verdict is 'request changes' (or reject), with a reason",
          "Would you merge this? The description makes false claims and there are real defects.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
