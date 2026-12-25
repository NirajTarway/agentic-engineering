"""A tiny model of why long sessions cost more. Standard library only.

Every turn, the agent re-reads the whole conversation so far. If a session starts with `start`
tokens of context (instructions, files) and each turn adds `grow` tokens, then the input read over
`turns` turns is  turns*start + grow*turns*(turns-1)/2  -- it grows with the SQUARE of the turns.

    python usage_model.py --turns 30
    python usage_model.py --turns 10 --sessions 3
"""
from __future__ import annotations

import argparse

START, GROW = 4000, 1500  # guesses; change them with the flags


def session_tokens(turns: int, start: int = START, grow: int = GROW) -> int:
    """Total input tokens read across all turns of ONE session."""
    return turns * start + grow * turns * (turns - 1) // 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--turns", type=int, default=30)
    ap.add_argument("--sessions", type=int, default=1)
    ap.add_argument("--start", type=int, default=START)
    ap.add_argument("--grow", type=int, default=GROW)
    a = ap.parse_args()
    total = a.sessions * session_tokens(a.turns, a.start, a.grow)
    print(f"sessions={a.sessions} turns_each={a.turns} input_tokens_read={total}")


if __name__ == "__main__":
    main()
