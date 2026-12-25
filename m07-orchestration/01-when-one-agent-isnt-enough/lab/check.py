"""Check script for M07-01. Standard library only.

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
import tax  # noqa: E402

PLACEHOLDER = "(write here)"
ACCEPTED = {1: {"single"}, 3: {"sequential"}, 5: {"sequential", "single"}}
KEYWORDS = {
    2: r"independent|separate|different files?|no shared|conflict|small|overhead|tax|not worth|worth",
    3: r"depend|order|step|context|big|large|conflict|one after|sequence",
    4: r"research|read|recommend|first|then|decid|before",
    5: r"same|conflict|hot ?spot|overlap|shared|cli\.py|merge",
}


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def rows(text: str) -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 5 and cells[0].isdigit():
            out[int(cells[0])] = cells
    return out


def number(s: str) -> float | None:
    m = re.search(r"\d+(\.\d+)?", s)
    return float(m.group()) if m else None


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"Tally's tests still pass ({tail})", "Run `python -m pytest`.")

    f = ROOT / "ORCHESTRATION.md"
    text = f.read_text(encoding="utf-8") if f.exists() else ""
    check(bool(text), "ORCHESTRATION.md exists", "Copy ORCHESTRATION.template.md to ORCHESTRATION.md.")
    rs = rows(text)
    valid = {i: (rs[i][1].lower().split() or [""])[0].strip("*`") for i in rs}
    check(all(i in rs and valid[i] in {"single", "sequential", "parallel"} for i in range(1, 6)),
          "All five items have a decision: single, sequential or parallel",
          "Start the Decision cell with exactly one of those three words.")
    check(all(i in rs and words(rs[i][2]) >= 10 for i in range(1, 6)), "Every decision has a reason (10+ words)",
          "Say why, in your own words.")
    for i, ok_set in ACCEPTED.items():
        check(i in rs and valid.get(i) in ok_set, f"Item {i}: the decision is defensible",
              {1: "A five-line typo does not need a team.",
               3: "Dependent steps, too big for one context: one agent after another, with notes between.",
               5: "Two changes to the same lines would conflict if run at the same time."}[i])
    for i, pat in KEYWORDS.items():
        check(i in rs and bool(re.search(pat, rs[i][2], re.I)), f"Item {i}: the reason addresses the real issue",
              "Re-read the item: what is special about it?")
    nums = all(i in rs and number(rs[i][3]) is not None and number(rs[i][4]) is not None for i in range(1, 6))
    check(nums, "Time estimates are numbers (alone, and with the plan)", "Put a number of minutes in each of the last two columns.")
    if nums:
        check(all(number(rs[i][4]) >= number(rs[i][3]) * 0.5 for i in rs if valid.get(i) == "parallel"),
              "No parallel plan claims more than a halving of time", "Briefing, merging and reviewing take time too.")

    be = section(text, "Break-even")
    got = {int(m.group(1)): int(m.group(2)) for m in re.finditer(r"agents=(\d+)\s+break_even_minutes=(\d+)", be)}
    check(got.get(2) == tax.break_even(2) and got.get(3) == tax.break_even(3),
          f"Break-even lines are copied correctly ({tax.break_even(2)} for 2 agents, {tax.break_even(3)} for 3)",
          "Run `python tax.py --break-even --agents 2` (and 3) and copy the lines exactly.")
    check(words(re.sub(r"agents=\d+\s+break_even_minutes=\d+", "", be)) >= 15,
          "Break-even: you say what it means for item 2", "A sentence or two, at least 15 words.")
    sup = section(text, "How many agents can I supervise?")
    check(words(sup) >= 30 and bool(re.search(r"\d", sup)), "Supervision: an honest number and why (30+ words)",
          "Give a number, and what limits it.")
    check(words(section(text, "My rule of thumb")) >= 25, "A rule of thumb for next time (25+ words)", "At least 25 words.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
