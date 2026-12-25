"""Ledger helpers, as an agent first wrote them (M01-04). They work, but they are old-style and half-typed.

Your job: make them modern and truthfully typed, and keep tests/test_ledger.py (the spec) green.
"""
import os
from typing import Any, Dict, List, Optional


def parse_entry(line):
    """Turn "Asha,expense,12.50" into an entry. Blank lines and lines starting with # give None."""
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    name, kind, amount = [part.strip() for part in line.split(",")]
    if kind not in ("expense", "payment"):
        raise ValueError("unknown kind: %s" % kind)
    whole, _, frac = amount.partition(".")
    cents = int(whole) * 100 + int((frac + "00")[:2])
    return {"name": name, "kind": kind, "cents": cents}


def load_entries(path):
    """Read a file of entries. A missing file gives an empty list (and a printed warning)."""
    entries = []
    if not os.path.exists(path):
        print("warning: no such file: %s" % path)
        return entries
    with open(path) as handle:
        for line in handle:
            entry = parse_entry(line)
            if entry:
                entries.append(entry)
    return entries


def total(entries: List[Dict[str, Any]]) -> float:
    """The sum of the cents of all expense entries."""
    result = 0
    for entry in entries:
        if entry["kind"] == "expense":
            result += entry["cents"]
    return result


def find(entries: list, name: str) -> Dict[str, Any]:
    """The first entry for this name, or None if there is none."""
    for entry in entries:
        if entry["name"] == name:
            return entry
    return None


def format_entry(entry: Dict[str, Any]) -> str:
    """Show an entry as 'Asha: expense 12.50'."""
    return "%s: %s %d.%02d" % (entry["name"], entry["kind"], entry["cents"] // 100, entry["cents"] % 100)


def largest(entries: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """The entry with the most cents, or None for no entries."""
    if not entries:
        return None
    return max(entries, key=lambda e: e["cents"])
