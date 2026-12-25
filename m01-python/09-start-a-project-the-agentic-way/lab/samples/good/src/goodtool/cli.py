"""Command line for goodtool."""

import sys

from goodtool.core import count_words


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("usage: goodtool WORD [WORD...]", file=sys.stderr)
        return 2
    print(count_words(" ".join(args)))
    return 0
