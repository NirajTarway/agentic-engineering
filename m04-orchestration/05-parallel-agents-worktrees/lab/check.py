"""Check script for M04-05. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PROJ = ROOT / "work" / "proj"
PLACEHOLDER = "(write here)"
MARKERS = re.compile(r"^(<{7}|={7}|>{7})( |$)", re.M)


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=PROJ, capture_output=True, text=True, encoding="utf-8")


def pytest(*targets: str) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(PROJ / "src"), str(ROOT / "acceptance")]))
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(PROJ), "-c", str(PROJ / "pyproject.toml"), *targets],
                          cwd=PROJ, env=env, capture_output=True, text=True, timeout=300)


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    exists = (PROJ / ".git").exists()
    check(exists, "work/proj exists", "Run `python setup_repo.py` (or `--scripted`) first.")
    if exists:
        branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        check(branch == "main", f"work/proj is on main (on '{branch}')", "Merge into main: `git switch main`.")
        status = git("status", "--porcelain").stdout.strip()
        check(not status, "main has nothing uncommitted (no merge half-done)", "Finish and commit the merge: " + status[:80])
        branches = git("branch", "--list").stdout
        for b in ("feature-a", "feature-b"):
            root = git("rev-list", "--max-parents=0", "main").stdout.split()[:1]
            own = git("rev-list", "--count", b, "--not", *root).stdout.strip() if root else "0"
            check(b in branches and own.isdigit() and int(own) >= 1, f"branch {b} exists and has its own commit(s)",
                  "Keep the feature branches; each must hold the commits of its agent.")
        # each feature branch must be an ancestor of main (merged)
        for b in ("feature-a", "feature-b"):
            merged = git("merge-base", "--is-ancestor", b, "main").returncode == 0
            check(merged, f"{b} is merged into main", f"`git merge {b}` while on main.")
        merges = git("log", "--merges", "--oneline", "main").stdout.strip().splitlines()
        check(len(merges) >= 1, "main has a merge commit (the second merge could not fast-forward)",
              "Use `git merge feature-a`, then `git merge feature-b`, and commit the resolved merge.")
        tracked = git("ls-files").stdout.split()
        bad = []
        for rel in tracked:
            p = PROJ / rel
            if p.suffix in {".py", ".md", ".toml", ".txt", ".json"} and p.exists():
                try:
                    if MARKERS.search(p.read_text(encoding="utf-8")):
                        bad.append(rel)
                except UnicodeDecodeError:
                    pass
        check(not bad, "No conflict markers left in any file", "Search for <<<<<<<, ======= and >>>>>>> in: " + ", ".join(bad))
        wt = [ln for ln in git("worktree", "list").stdout.splitlines() if ln.strip()]
        check(len(wt) == 1, f"The extra worktrees are cleaned up (found {len(wt)} worktree(s))",
              "After merging: `git worktree remove ../proj-a` and `../proj-b`.")

        r = pytest("tests")
        tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        check(r.returncode == 0, f"Tally's own tests pass on main ({tail})", "Run them in work/proj.")
        for name, f in (("A: --sort amount", "feature_a_test.py"), ("B: --limit", "feature_b_test.py"),
                        ("A and B together: the two biggest", "combined_test.py")):
            r = pytest(str(ROOT / "acceptance" / f))
            check(r.returncode == 0, f"Acceptance ({name}) passes on main",
                  "After resolving a conflict, check the LOGIC too: sort first, then limit." if "together" in name else
                  "That feature is missing or broken on main.")

    lf = ROOT / "MERGE_LOG.md"
    text = lf.read_text(encoding="utf-8") if lf.exists() else ""
    check(bool(text), "MERGE_LOG.md exists", "Copy MERGE_LOG.template.md to MERGE_LOG.md.")
    plan = section(text, "Plan")
    check(words(plan) >= 25 and bool(re.search(r"cli\.py|same file|conflict", plan, re.I)), "MERGE_LOG: Plan (25+ words, says which file both touch)", "")
    conf = section(text, "The conflict")
    check(words(conf) >= 30 and bool(re.search(r"cli\.py", conf)) and bool(re.search(r"kept|both|chose|combined|resolved", conf, re.I)),
          "MERGE_LOG: the conflict (30+ words: which file, what you decided)", "")
    integ = section(text, "Integration check")
    check(words(integ) >= 20 and bool(re.search(r"pytest|acceptance|combined|sort", integ, re.I)),
          "MERGE_LOG: the integration check after the merge (20+ words)", "What did you run, and what did it show?")
    check(words(section(text, "Cleanup")) >= 10 and "worktree" in section(text, "Cleanup"),
          "MERGE_LOG: cleanup (names `git worktree`)", "")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
