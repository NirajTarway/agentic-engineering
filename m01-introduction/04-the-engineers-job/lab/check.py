"""Check script for M01-04. Standard library only.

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
    "src/tally/__init__.py": "faacbaefcaf8ef0b416c6d5da8af86467be945c5899c7f5a1e20c7f6588fd8ed",
    "src/tally/balances.py": "53e970d1c345cb941ce368c5f679113c6c961a5bc2f7d0f3afe68f6af3c6b2a4",
    "src/tally/cli.py": "37a40cb90bf4a62887dc0d4b26beac8b5675148dd7f47a85b83064613abf3045",
    "src/tally/expenses.py": "01c6f4742aec032810ad273ff6d46c2840e58832fc1720701eb56da870408b6c",
    "src/tally/shares.py": "d54e3065f4d479ba5d27300fb8d1729dbfbea70bbbc6aa1ed25570ce8a1bf8c0",
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
    "setup_branches.py": "ebc54a9663a69c8a60c3b79a30da0adea424d901a0d0e9086256b875be5e814a",
    "prs/pr1/src/tally/totals.py": "aa0f00723472f8c31bec6e5eb44a5932a4891ead4c7a97c7a7e2facd5caa66bb",
    "prs/pr1/tests/test_totals.py": "ef450b0749bf32ccac13e263316638914d5a3c31da977f163a2973771faced09",
    "prs/pr2/src/tally/settle.py": "2ff2d438093c8a2f706abfb10557737df1c52f57a4a27b64196bc5a95b5e76e6",
    "prs/pr2/tests/test_settle.py": "0e01fad75bd0019410db0796134bc573da83d3a27c6c28d1abb38cd23ff0d32f",
    "prs/pr3/src/tally/cli.py": "9f32bc630b968344004070d3f20d7402658177782d115dbabc717297d16db870",
    "prs/pr3/src/tally/expenses.py": "f7283cd62d134646a5b62a3011dd4653528774f619d3c361f949b667061eee85",
    "prs/pr3/tests/test_cli_version.py": "d5054b1656c19a7957ca9d88066b6fb0aec17c45d28cbcb0c6a9d81a702f831a",
}

BRANCHES = ["pr-1-per-person-totals", "pr-2-settle-up", "pr-3-version-flag"]
# Reference verdicts. PR 3 is correct code but mixes in unrelated changes: ask for a split.
REFERENCE = {1: "approve", 2: "request changes", 3: "request changes"}
# The reason must point at the real problem. Any one of these words is enough.
MUST_MENTION = {
    2: ["zero", "0-cent", "0 cent", "0 cents", "both", "same time", "simultaneous", "elif", "four people", "2+2",
        "two creditors", "two debtors", "missing test", "untested", "not tested", "no test", "edge case", "empty payment"],
    3: ["unrelated", "scope", "separate", "split", "reword", "wording", "message", "expenses.py", "not part",
        "out of scope", "tidied", "robust"],
}
PLACEHOLDER = "(write here)"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading_re: str) -> str | None:
    m = re.search(rf"^##\s+{heading_re}[^\n]*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def parse_pr(body: str) -> tuple[str | None, str]:
    """Return (verdict, reason) from a '## PR n' section."""
    v = re.search(r"^\s*Verdict:\s*(approve|request changes)\b", body, flags=re.IGNORECASE | re.MULTILINE)
    r = re.search(r"^\s*Reason:\s*(.*)\Z", body, flags=re.IGNORECASE | re.MULTILINE | re.DOTALL)
    return (v.group(1).lower() if v else None), (r.group(1).strip() if r else "")


def git_branches(repo: Path) -> set[str]:
    if not repo.is_dir():
        return set()
    try:
        p = subprocess.run(["git", "branch", "--format=%(refname:short)"], cwd=repo, capture_output=True, text=True)
    except FileNotFoundError:
        return set()
    return set(p.stdout.split()) if p.returncode == 0 else set()


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []
    add = lambda ok, label, hint="": results.append((bool(ok), label, hint))

    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "the lab's own tests pass", "run `pytest` in the lab folder")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "lab code and tests unchanged", f"restore: {', '.join(bad)}" if bad else "")

    have = git_branches(ROOT / "review-repo")
    add(set(BRANCHES) <= have, "review-repo/ exists with the three PR branches", "run `python setup_branches.py`")

    path = ROOT / "REVIEW.md"
    if not path.exists():
        add(False, "REVIEW.md exists", "copy REVIEW.template.md to REVIEW.md")
        text = ""
    else:
        add(True, "REVIEW.md exists")
        text = path.read_text(encoding="utf-8")

    ev = section(text, r"Evidence I gathered") or ""
    add(words(ev) >= 20, f"evidence section has at least 20 words ({words(ev)} found)",
        "say what you ran and read: which commands, which branch, what you saw")

    for n in (1, 2, 3):
        body = section(text, rf"PR\s*{n}\b")
        verdict, reason = parse_pr(body) if body is not None else (None, "")
        add(verdict is not None, f"PR {n} has a verdict (approve / request changes)", f"under '## PR {n}' write `Verdict: approve` or `Verdict: request changes`")
        add(words(reason) >= 15, f"PR {n} reason has at least 15 words ({words(reason)} found)", "start a line with `Reason:` and write full sentences")
        if verdict is not None:
            add(verdict == REFERENCE[n], f"PR {n} verdict matches the reference",
                {1: "this one is correct and focused: what would you actually object to?",
                 2: "run its code on more than the cases its own tests use; what does the description claim?",
                 3: "the new flag is fine. Read the whole diff, not just the feature: what else changed?"}[n])
            if n in MUST_MENTION:
                low = reason.lower()
                add(any(k in low for k in MUST_MENTION[n]), f"PR {n} reason names the actual problem",
                    {2: "find an input where the output is wrong or odd, and say what it is and which test is missing",
                     3: "name the changes that are not part of the ticket and say what you want done with them"}[n])

    print("\nM01-04 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
