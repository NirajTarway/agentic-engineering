"""Capstone check script. Standard library only (git and pytest must be installed).

Run from the starter folder (your project):  python check.py
Exit code 0 = all checks pass, 1 = something failed.

IT CANNOT JUDGE QUALITY. It verifies that the artifacts exist with their required sections, that the starter's tests are
unchanged, that your tests pass and cover your acceptance criteria by name, that the CI workflow is safe, and that every
commit names a task. Whether your spec is good, your review careful and your report honest is for you and your reviewer:
use the rubric in the capstone README.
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
PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}
STARTER_REQUIREMENTS = "pytest>=8\n-e .\n"
RUBRIC = [("Spec quality", 20), ("Task breakdown and context", 10), ("Harness", 20), ("Review quality", 20),
          ("Evidence and traceability", 15), ("Report and reflection", 15)]
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str, level: str = "##") -> str:
    m = re.search(rf"^{level}[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^#{{1,{len(level)}}}[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def read(name: str) -> str:
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def git(*args: str):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main() -> int:
    # ---- milestone 1: SPEC.md
    spec = read("SPEC.md")
    thin = [s for s in ("Goal", "Scope", "Non-goals", "Assumptions and open questions") if words(section(spec, s)) < 15]
    check(bool(spec.strip()) and PLACEHOLDER not in spec and not thin, "SPEC.md is complete: Goal, Scope, Non-goals, Acceptance criteria, Assumptions",
          ("thin: " + ", ".join(thin)) if thin else "copy SPEC.template.md to SPEC.md and fill it in")
    acs = re.findall(r"^\s*[-*]?\s*(AC\d+)\s*:\s*(\S.*)$", section(spec, "Acceptance criteria"), re.M)
    ids = [a for a, _ in acs]
    check(len(acs) >= 5 and len(set(ids)) == len(ids) and all(words(t) >= 6 for _, t in acs), f"SPEC.md has 5+ distinct acceptance criteria AC1.. with 6+ words each (found {len(acs)})")
    check(len(re.findall(r"^\s*(?:[-*]|\d+[.)])\s+\S", section(spec, "Non-goals"), re.M)) >= 3 or words(section(spec, "Non-goals")) >= 20, "SPEC.md lists non-goals")

    # ---- milestone 2: TASKS.md and AGENTS.md
    tasks = read("TASKS.md")
    task_ids = re.findall(r"^##[ \t]+(T\d+)\b", tasks, re.M)
    check(len(task_ids) >= 4 and PLACEHOLDER not in tasks and all(re.search(r"Done when:\s*\S", section(tasks, t_, "##").replace(PLACEHOLDER, "")) for t_ in task_ids),
          f"TASKS.md has 4+ tasks T1.., each with a 'Done when:' line (found {len(task_ids)})")
    ag = read("AGENTS.md")
    check(bool(ag.strip()) and PLACEHOLDER not in ag and all(words(section(ag, s)) >= 12 for s in ("Commands", "Conventions", "Boundaries"))
          and re.search(r"pytest", section(ag, "Commands")) is not None and re.search(r"protected|tests/", section(ag, "Boundaries"), re.I) is not None,
          "AGENTS.md has Commands (with pytest), Conventions and Boundaries (naming the protected tests)")

    # ---- milestone 3: harness
    changed = [f for f, h in PROTECTED.items() if not (ROOT / f).exists() or sha(ROOT / f) != h]
    check(not changed, "the starter's tests are unchanged (protected)", "edited or missing: " + ", ".join(changed))
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"), "--rootdir", str(ROOT), "tests"],
                       cwd=ROOT, capture_output=True, text=True, timeout=600)
    check(p.returncode == 0, "pytest passes (the same command CI runs)", (p.stdout.strip().splitlines() or [""])[-1])
    new_tests = [f for f in (ROOT / "tests").glob("test_*.py") if f"tests/{f.name}" not in PROTECTED]
    n_new = sum(len(re.findall(r"^\s*def test_", f.read_text(encoding="utf-8"), re.M)) for f in new_tests)
    check(n_new >= 6, f"you added 6+ tests of your own in new files (found {n_new})")
    blob = "\n".join(f.read_text(encoding="utf-8") for f in (ROOT / "tests").glob("*.py")) if (ROOT / "tests").exists() else ""
    missing = [a for a in ids if not re.search(rf"(?<![A-Za-z0-9]){a}(?![0-9])", "\n".join(f.read_text(encoding="utf-8") for f in new_tests), re.I)]
    check(bool(ids) and not missing, "every acceptance criterion is named in a test (a test name, docstring or comment containing ACn, such as test_ac3_...)",
          "not covered: " + ", ".join(missing))
    ci_text = read(".github/workflows/ci.yml")
    check(bool(re.search(r"^on:", ci_text, re.M)) and re.search(r"permissions:\s*\n\s+contents:\s*read", ci_text) and "pytest" in ci_text
          and "timeout-minutes" in ci_text and "pull_request_target" not in ci_text and "secrets." not in ci_text,
          "the CI workflow runs pytest with contents: read, a timeout, no secrets and no pull_request_target")
    req = read("requirements.txt").replace("\r\n", "\n")
    review = read("REVIEW.md")
    check(req == STARTER_REQUIREMENTS or re.search(r"dependenc", review, re.I) is not None and re.search(r"dependenc", read("REPORT.md"), re.I) is not None,
          "no new dependency, or it is justified in both REVIEW.md and REPORT.md")

    # ---- milestone 4 and 5: review and pull request
    miss_rev = [t_ for t_ in task_ids if words(section(review, t_)) < 15]
    final = section(review, "Final review")
    boxes = re.findall(r"^\s*-\s*\[([ xX])\]\s*(.+)$", final, re.M)
    check(bool(task_ids) and not miss_rev and PLACEHOLDER not in review, "REVIEW.md has a note (15+ words) for every task", "missing: " + ", ".join(miss_rev))
    check(len(boxes) >= 6 and all(b[0].lower() == "x" and words(b[1]) >= 8 for b in boxes), "the Final review has six ticked items, each with an explanation (8+ words)")
    pr = read("PULL_REQUEST.md")
    check(bool(pr.strip()) and PLACEHOLDER not in pr and all(words(section(pr, s)) >= 12 for s in ("What", "Why", "How it was tested", "Risks", "Review notes")),
          "PULL_REQUEST.md is complete (What, Why, How it was tested, Risks, Review notes)")

    # ---- milestone 6: report
    rep = read("REPORT.md")
    need = {"Summary": 60, "What I delegated": 30, "What I did myself": 30, "Evidence it works": 30, "What went wrong": 40, "Cost": 20, "What I would do differently": 30}
    thin = [s for s, n in need.items() if words(section(rep, s)) < n]
    check(bool(rep.strip()) and PLACEHOLDER not in rep and not thin, "REPORT.md is complete (every section meets its minimum length)", "thin: " + ", ".join(thin))
    rows = {}
    for line in section(rep, "Self-assessment").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4:
            rows[cells[0].replace("*", "").strip()] = cells[1:]
    ok = True
    total = 0
    for name, mx in RUBRIC:
        r = rows.get(name)
        if not r or not r[1].isdigit() or int(r[1]) > mx or words(r[2]) < 6:
            ok = False
        else:
            total += int(r[1])
    tot = rows.get("Total")
    check(ok and tot is not None and tot[1].isdigit() and int(tot[1]) == total,
          "the self-assessment scores each criterion within its maximum, with a reason, and the total adds up", f"your scores add up to {total}")

    # ---- traceability in git
    rc, out = git("rev-parse", "--show-toplevel")
    own = rc == 0 and Path(out.strip()).resolve() == ROOT
    check(own, "this folder is its own git repository", "run: git init -b main   and commit the starter as your baseline")
    if own:
        commits = git("log", "--reverse", "--format=%H%x1f%s%x1f%b%x1e")[1].split("\x1e")
        commits = [c.strip("\n") for c in commits if c.strip()]
        after = commits[1:]
        no_task = [c.split("\x1f")[1] for c in after if not (set(re.findall(r"\bT\d+\b", c)) & set(task_ids))]
        check(len(after) >= 6 and not no_task, f"6+ commits after the baseline, and each names a task from TASKS.md (found {len(after)})",
              "without a task id: " + "; ".join(no_task[:3]))
        all_shas = git("rev-list", "--reverse", "HEAD")[1].split()

        def files_of(c: str, only_added: bool) -> list[str]:
            flt = ["--diff-filter=A"] if only_added else []
            return git("diff-tree", "--root", "--no-commit-id", "--name-only", "-r", *flt, c)[1].split()

        first_test = next((i for i, c in enumerate(all_shas) if i >= 1 and any(re.fullmatch(r"tests/test_\w+\.py", f) and f not in PROTECTED for f in files_of(c, True))), None)
        first_src = next((i for i, c in enumerate(all_shas) if i >= 1 and any(f.startswith("src/") for f in files_of(c, False))), None)
        check(first_test is not None and (first_src is None or first_test <= first_src), "tests first: a commit that adds your tests comes no later than the first commit that changes src/",
              f"first new test file in commit #{first_test}, first src change in #{first_src}")
        check(git("status", "--porcelain")[1].strip() == "", "the working tree is clean (everything committed)")
    else:
        check(False, "6+ commits after the baseline, and each names a task from TASKS.md", "needs git")
        check(False, "tests first: a commit that adds your tests comes no later than the first commit that changes src/", "needs git")
        check(False, "the working tree is clean (everything committed)", "needs git")
    leaks = []
    for f in ROOT.rglob("*"):
        if f.is_file() and ".git" not in f.parts and ".venv" not in f.parts and f.suffix in {".py", ".md", ".txt", ".yml", ".yaml", ".json", ".toml", ".csv", ".cfg", ".env"} and f.name != "check.py":
            if re.search(r"sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{12,}", f.read_text(encoding="utf-8", errors="ignore")):
                leaks.append(f.name)
    check(not leaks, "no key-like strings in any file", ", ".join(leaks))

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    print("\nReminder: this check cannot judge quality. Self-assess against the rubric in the capstone README.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
