"""Build the practice repository and its two worktrees.

    python setup_repo.py [--scripted]

Creates work/proj (branch main) and the worktrees work/proj-a (branch feature-a) and work/proj-b
(branch feature-b), all from the same starting commit. With --scripted, it also commits prepared
implementations of the two tasks on the two branches (for learners without two agents to run).
Refuses to overwrite an existing work/ folder. Needs git. Standard library only.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"

PARSER_OLD = '    sub.add_parser("list", help="show all expenses")\n'
PARSER_A = ('    lst = sub.add_parser("list", help="show all expenses")\n'
            '    lst.add_argument("--sort", choices=["amount"], help="order by amount, biggest first")\n')
PARSER_B = ('    lst = sub.add_parser("list", help="show all expenses")\n'
            '    lst.add_argument("--limit", type=int, help="show only the first N")\n')
LOOP_OLD = "    else:\n        for e in expenses:\n"
LOOP_A = ('    else:\n        shown = sorted(expenses, key=lambda x: -x.amount_cents) if args.sort == "amount" else expenses\n'
          "        for e in shown:\n")
LOOP_B = ("    else:\n        shown = expenses[: args.limit] if args.limit else expenses\n        for e in shown:\n")


def git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.invalid", "-c", "core.autocrlf=false",
                    *args], cwd=cwd, check=True, capture_output=True, text=True)


def edit(cwd: Path, parser_new: str, loop_new: str) -> None:
    p = cwd / "src" / "tally" / "cli.py"
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert PARSER_OLD in s and LOOP_OLD in s
    p.write_text(s.replace(PARSER_OLD, parser_new).replace(LOOP_OLD, loop_new), encoding="utf-8", newline="\n")


def build(scripted: bool) -> None:
    if WORK.exists():
        raise SystemExit(f"{WORK} already exists; remove it yourself (by its exact path) if you want a fresh start")
    proj = WORK / "proj"
    proj.mkdir(parents=True)
    git(proj, "init", "-q", "-b", "main")
    shutil.copytree(HERE / "src", proj / "src", ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
    shutil.copytree(HERE / "tests", proj / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(HERE / "pyproject.toml", proj / "pyproject.toml")
    (proj / ".gitignore").write_text("__pycache__/\n.pytest_cache/\n", encoding="utf-8")
    git(proj, "add", "-A")
    git(proj, "commit", "-q", "-m", "base: Tally")
    git(proj, "worktree", "add", "-q", "../proj-a", "-b", "feature-a")
    git(proj, "worktree", "add", "-q", "../proj-b", "-b", "feature-b")
    if scripted:
        for folder, pn, ln, msg in (("proj-a", PARSER_A, LOOP_A, "A: list --sort amount"),
                                    ("proj-b", PARSER_B, LOOP_B, "B: list --limit N")):
            edit(WORK / folder, pn, ln)
            git(WORK / folder, "add", "-A")
            git(WORK / folder, "commit", "-q", "-m", msg)


if __name__ == "__main__":
    build("--scripted" in sys.argv)
    print("Built work/proj (main), work/proj-a (feature-a), work/proj-b (feature-b).")
