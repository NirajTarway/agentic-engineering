"""Check script for M08-04. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
FUNCTIONS = ["validate", "share_out", "compute_balances", "settle_up", "apply_transfers", "verify_plan", "format_plan", "settle_payments"]
ANSWER_HASHES = {"1": "eab485b6c779e190", "2": "2020ac2e1808faf5", "3": "cd6b21c7e2fab854", "4": "92730c07a948afe9", "5": "0505739f4aedd15e"}
TRUTH = {"C1": {"false", "partly"}, "C2": {"false", "partly"}, "C3": {"true"}, "C4": {"true"}, "C5": {"true"}}
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def main() -> int:
    # the module is evidence: unchanged
    mod = ROOT / "src" / "tally" / "settle.py"
    t = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"),
                        "--rootdir", str(ROOT), "tests"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    check(t.returncode == 0, "the tests still pass (you changed nothing you should not have)", (t.stdout.strip().splitlines() or [""])[-1])

    wp = ROOT / "WALKTHROUGH.md"
    text = wp.read_text(encoding="utf-8") if wp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "WALKTHROUGH.md exists with no placeholders left",
          "copy WALKTHROUGH.template.md to WALKTHROUGH.md and fill it in")
    check(words(section(text, "What the module is for")) >= 15, "'What the module is for' is written (15+ words)")
    how = section(text, "How it works")
    used = [f for f in FUNCTIONS if f in how]
    check(words(how) >= 80 and len(used) >= 5, "'How it works' is in your words (80+ words, names at least 5 of the functions)",
          f"functions named: {len(used)}; name them in the order they are used")
    claims = {}
    for line in section(text, "Claims I verified").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and re.fullmatch(r"C\d+", cells[0]):
            claims[cells[0]] = cells
    check(len(claims) >= 3 and all(all(c) for c in claims.values()), "at least three claims are verified, every cell filled",
          "id, claim, command, observed, verdict")
    check(all(c[4].lower() in {"true", "false", "partly"} for c in claims.values()) and bool(claims), "every verdict is true, false or partly")
    check(all(re.search(r"python|pytest|settle|import|\(", c[2]) and re.search(r"\d|\{|\[|error|Error|raise", c[3]) for c in claims.values()) and bool(claims),
          "every claim has a command you ran and what you observed", "paste the command and the output you actually saw")
    wrong = [k for k, c in claims.items() if k in TRUTH and c[4].lower() not in TRUTH[k]]
    check(not wrong and any(k in claims and TRUTH[k] != {"true"} for k in ("C1", "C2")),
          "your verdicts agree with what the code really does, and you caught at least one wrong claim",
          ("check by running: " + ", ".join(wrong)) if wrong else "if none of your three was false, verify more claims, especially ones with specific details")
    check(words(section(text, "What I still do not understand")) >= 10, "'What I still do not understand' is a real question (10+ words)")

    # the quiz
    ap = ROOT / "answers.txt"
    given = {}
    if ap.exists():
        for line in ap.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\s*(\d)\s*[:.)-]\s*([A-Da-d])\s*$", line)
            if m:
                given[m.group(1)] = m.group(2).upper()
    right = [q for q, h in ANSWER_HASHES.items() if q in given and hashlib.sha256(f"m05-04:{q}:{given[q]}".encode()).hexdigest()[:16] == h]
    check(len(given) == 5, "answers.txt has an answer for all five questions", "one line per question, like '1: B'")
    check(len(right) >= 4, f"at least 4 of 5 quiz answers are right (you have {len(right)})",
          "wrong: " + ", ".join(q for q in ANSWER_HASHES if q not in right) + ". Predict again, then run the code to see why.")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
