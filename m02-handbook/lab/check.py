"""Check script for the M02 concept-to-practice lab. Standard library only.

Run from the lab folder:  python check.py
It checks the SHAPE of your CONCEPT_MAP.md: all twelve sections, filled in, long enough, with an
"Evidence" line that names something checkable. It cannot judge whether your answers are GOOD.
Use RUBRIC.md for that (self-assessment, or a reviewer).
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here"
CHAPTERS = 12
MIN_WORDS = 25
CHECKABLE_WORDS = {"test", "tests", "command", "file", "script", "log", "output", "diff", "ci", "check", "commit", "report", "folder", "hook"}


def words(text: str) -> int:
    return len(re.findall(r"\w+", text))


def sections(text: str) -> dict[int, str]:
    found: dict[int, str] = {}
    for m in re.finditer(r"^##\s+Chapter\s+(\d+)\b[^\n]*\n(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL):
        found[int(m.group(1))] = m.group(2)
    return found


def field(body: str, label: str) -> str:
    m = re.search(rf"\*\*{re.escape(label)}:\*\*\s*(.*?)(?=^\*\*[A-Z][^*]*:\*\*|\Z)", body, flags=re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    path = ROOT / "CONCEPT_MAP.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    add(bool(text), "CONCEPT_MAP.md exists", "copy CONCEPT_MAP.template.md to CONCEPT_MAP.md")

    m = re.search(r"^##\s+My project\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    proj = m.group(1) if m else ""
    add(bool(proj) and PLACEHOLDER not in proj and words(proj) >= 20, "'My project' describes a real project (20+ words)",
        "describe what it does, who uses it and how long it will live")

    secs = sections(text)
    missing = [n for n in range(1, CHAPTERS + 1) if n not in secs]
    add(not missing, f"all {CHAPTERS} chapter sections are present", f"missing chapters: {missing}")

    left = [n for n, body in secs.items() if PLACEHOLDER in body]
    add(bool(secs) and not left, "no '(write here' placeholder is left", f"still to fill: chapters {sorted(left)}")

    fields = ["Where it applies", "What I would do", "Evidence I would want"]
    short = [n for n in range(1, CHAPTERS + 1) if n in secs and sum(words(field(secs[n], f)) for f in fields) < MIN_WORDS]
    add(bool(secs) and not short, f"every section has {MIN_WORDS}+ words in its three parts", f"too short: chapters {short}")

    nolabel = [n for n in range(1, CHAPTERS + 1) if n in secs and not all(field(secs[n], f) for f in fields)]
    add(bool(secs) and not nolabel, "every section has all three labelled parts (Where it applies / What I would do / Evidence I would want)",
        f"check the labels in chapters {nolabel}")

    weak: list[int] = []
    for n in range(1, CHAPTERS + 1):
        if n not in secs:
            continue
        ev = field(secs[n], "Evidence I would want")
        wl = {w.lower() for w in re.findall(r"[A-Za-z]+", ev)}
        if words(ev) < 5 or not ("`" in ev or wl & CHECKABLE_WORDS):
            weak.append(n)
    add(bool(secs) and not weak, "every 'Evidence' line names something checkable (a command, a file, a test, a log, ...)",
        f"make the evidence concrete in chapters {weak}")

    bodies = [re.sub(r"\s+", " ", secs[n]).strip().lower() for n in range(1, CHAPTERS + 1) if n in secs]
    add(bool(bodies) and len(set(bodies)) == len(bodies), "no two sections are identical (no copy-paste)", "each chapter needs its own answer")

    passed = sum(1 for ok, _, _ in results if ok)
    print("M02 concept-to-practice check\n")
    for ok, name, hint in results:
        print(("  ✔ " if ok else "  ✘ ") + name)
        if not ok and hint:
            print(f"      hint: {hint}")
    print(f"\n{passed}/{len(results)} checks passed")
    print("\nNote: this checks the shape of your answers, not their quality. See RUBRIC.md.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
