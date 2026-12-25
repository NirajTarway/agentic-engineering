"""A small model of the orchestration tax. Standard library only.

    python tax.py --task-minutes 120 --agents 3
    python tax.py --break-even --agents 3

One person doing the work alone takes `task_minutes`. With n agents running in parallel, the person's
elapsed time is: briefing each agent + the longest agent's work (task/n) + merging + reviewing each result.
The defaults are guesses; change them to your own numbers with the flags.
"""
from __future__ import annotations

import argparse

BRIEF, MERGE, REVIEW = 10, 15, 15  # minutes: per agent, per extra agent merged, per agent


def parallel_minutes(task: int, n: int, brief: int = BRIEF, merge: int = MERGE, review: int = REVIEW) -> float:
    return brief * n + task / n + merge * (n - 1) + review * n


def break_even(n: int, **kw: int) -> int:
    """Smallest whole number of task minutes for which n agents in parallel beat doing it alone."""
    t = 1
    while parallel_minutes(t, n, **kw) >= t:
        t += 1
    return t


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--agents", type=int, default=2)
    ap.add_argument("--task-minutes", type=int, default=120)
    ap.add_argument("--break-even", action="store_true")
    ap.add_argument("--brief", type=int, default=BRIEF)
    ap.add_argument("--merge", type=int, default=MERGE)
    ap.add_argument("--review", type=int, default=REVIEW)
    a = ap.parse_args()
    kw = {"brief": a.brief, "merge": a.merge, "review": a.review}
    if a.break_even:
        print(f"agents={a.agents} break_even_minutes={break_even(a.agents, **kw)}")
    else:
        p = parallel_minutes(a.task_minutes, a.agents, **kw)
        print(f"agents={a.agents} task_minutes={a.task_minutes} single_minutes={a.task_minutes} parallel_minutes={p:.0f}")


if __name__ == "__main__":
    main()
