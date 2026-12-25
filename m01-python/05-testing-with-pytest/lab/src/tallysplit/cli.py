"""Command line: tally-split FILE AMOUNT_CENTS, where FILE has one 'name shares' per line."""
import sys
from pathlib import Path

from tallysplit.splitter import split_by_shares


def read_shares(path: Path) -> dict[str, int]:
    shares: dict[str, int] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            name, count = line.split()
            shares[name] = int(count)
    return shares


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("usage: tally-split FILE AMOUNT_CENTS", file=sys.stderr)
        return 2
    try:
        parts = split_by_shares(int(args[1]), read_shares(Path(args[0])))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    for name in sorted(parts):
        print(f"{name} {parts[name]}")
    return 0
