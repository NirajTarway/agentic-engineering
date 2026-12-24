"""Check script for M06-01. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
PHASES = ["Plan", "Specify", "Design", "Build", "Test", "Review", "Release", "Maintain"]
PRACTICES = ["spec-first", "context engineering", "harness", "loop", "checkpoint", "orchestration", "risk"]
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str, level: str = "##") -> str:
    m = re.search(rf"^{level}[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^#{{1,{len(level)}}}[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def quotes(s: str) -> list[str]:
    return [q for q in re.findall(r'"([^"]+)"', s) if len(re.findall(r"\w+", q)) >= 5]


def main() -> int:
    ev_path = ROOT / "evidence" / "COMMITS.md"
    evidence = norm(ev_path.read_text(encoding="utf-8")) if ev_path.exists() else ""
    hashes = set(re.findall(r"^### ([0-9a-f]{7}) ", ev_path.read_text(encoding="utf-8"), re.M)) if ev_path.exists() else set()
    lesson_hashes = set(re.findall(r"^### ([0-9a-f]{7}) .*?Add lesson", ev_path.read_text(encoding="utf-8"), re.M)) if ev_path.exists() else set()
    fix_hashes = hashes - lesson_hashes
    check(len(lesson_hashes) == 3 and len(fix_hashes) == 4, "the evidence file is intact (3 lesson commits, 4 fix commits)", "restore evidence/COMMITS.md; do not edit it")

    cp = ROOT / "CASE_STUDY.md"
    text = cp.read_text(encoding="utf-8") if cp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "CASE_STUDY.md exists with no placeholders left",
          "copy CASE_STUDY.template.md to CASE_STUDY.md and fill it in")
    traced = section(text, "The lesson I traced")
    h = re.findall(r"\b[0-9a-f]{7}\b", traced)
    check(any(x in lesson_hashes for x in h), "you traced one of the three lesson commits (a hash from the evidence)", "name f699bb6, 21fe6dd or 568860a")

    missing, quoted, bad_practice, bad_quote = [], 0, [], []
    for ph in PHASES:
        s = section(text, ph, "###")
        if not s.strip():
            missing.append(ph)
            continue
        pr = re.search(r"^Practice:\s*(.+)$", s, re.M | re.I)
        if not pr or not any(p in pr.group(1).lower() for p in PRACTICES):
            bad_practice.append(ph)
        ev = re.search(r"^Evidence:\s*(.+)$", s, re.M | re.I)
        if ev and re.search(r"not shown", ev.group(1), re.I):
            continue
        qs = quotes(ev.group(1)) if ev else []
        if not qs:
            bad_quote.append(ph)
        elif all(norm(q) in evidence for q in qs):
            quoted += 1
        else:
            bad_quote.append(ph)
    check(not missing, "every SDLC phase has an entry (Plan, Specify, Design, Build, Test, Review, Release, Maintain)", "missing: " + ", ".join(missing))
    check(not bad_practice, "every phase names one of the course practices", "use: " + ", ".join(PRACTICES) + "; problems: " + ", ".join(bad_practice))
    check(quoted >= 5 and not bad_quote, "at least five phases quote the evidence exactly, and every other phase says 'not shown'",
          "quotes must be 5+ words and copied exactly; problems: " + ", ".join(bad_quote))
    check(all(words(section(text, ph, "###").split("Reading:", 1)[-1]) >= 12 for ph in PHASES if section(text, ph, "###").strip()),
          "every Reading is in your words (12+ words)", "say what the evidence shows, not only what it says")

    prob = section(text, "Problems found after the fact")
    items = re.split(r"^\s*\d+[.)]\s+", prob, flags=re.M)[1:]
    good = 0
    for it in items:
        hh = [x for x in re.findall(r"\b[0-9a-f]{7}\b", it) if x in fix_hashes]
        qs = quotes(it)
        if hh and qs and all(norm(q) in evidence for q in qs) and words(it) >= 30:
            good += 1
    check(good >= 2, "two problems found after the fact, each with a fix-commit hash, an exact quote and your analysis (30+ words)", f"you have {good}")

    imp = section(text, "Two improvements to the harness")
    imps = re.split(r"^\s*\d+[.)]\s+", imp, flags=re.M)[1:]
    check(len(imps) >= 2 and all(words(i) >= 20 and any(p in i.lower() for p in PRACTICES) for i in imps),
          "two improvements, each concrete (20+ words) and tied to a course practice", "name the practice you strengthen")
    nots = section(text, "What the repository does not show")
    check(words(nots) >= 25, "'What the repository does not show' is honest (25+ words)", "list things you cannot know from the public history")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
