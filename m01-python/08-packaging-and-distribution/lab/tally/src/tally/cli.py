"""Tally command line."""
import sys

from tally import __version__
from tally.money import split_cents


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--version"]:
        print(f"tally {__version__}")
        return 0
    if len(argv) < 3 or argv[0] != "split":
        print("usage: tally split AMOUNT_CENTS NAME [NAME...]  |  tally --version", file=sys.stderr)
        return 2
    try:
        amount = int(argv[1])
    except ValueError:
        print("amount must be whole cents", file=sys.stderr)
        return 2
    for name, cents in split_cents(amount, argv[2:]).items():
        print(f"{name} {cents}")
    return 0
