"""Check script for M03-08. Standard library only (plus pytest, used by bench.py).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import bench  # noqa: E402

PLACEHOLDER = "(write here)"


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def labels() -> list[str]:
    return sorted(p.stem for p in (ROOT / "results").glob("*.jsonl")) if (ROOT / "results").is_dir() else []


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    labs = labels()
    check(len(labs) >= 2, f"At least two result files in results/ (found {len(labs)})",
          "Run tasks for two labels, e.g. `python bench.py start baseline t1_negative_format`, then `finish`.")
    data = {lab: bench.load(lab) for lab in labs}
    common: list[str] = []
    if len(labs) >= 2:
        # the pair with the most tasks in common
        best = max(((a, b) for a in labs for b in labs if a < b),
                   key=lambda ab: len(set(data[ab[0]]) & set(data[ab[1]])))
        a, b = best
        common = sorted(set(data[a]) & set(data[b]))
    else:
        a = b = ""
    check(len(common) >= 4, f"Two labels share at least 4 tasks (found {len(common)})",
          "Run the SAME tasks for both setups, so the comparison is fair.")

    if len(common) >= 4:
        # Results must be real: re-run the hidden check on each recorded workspace.
        mismatch = []
        for lab in (a, b):
            for t in common:
                ws = bench.RUNS / lab / t
                if not ws.is_dir():
                    mismatch.append(f"{lab}/{t}: workspace missing")
                    continue
                ev = bench.evaluate(ws, t)
                now = ev["check_ok"] and ev["original_tests_ok"] and bench._only_added(ws / "tests")
                if now != data[lab][t]["passed"]:
                    mismatch.append(f"{lab}/{t}")
        check(not mismatch, "Recorded results match the workspaces (re-checked now)",
              "Do not edit result files; results are re-run against runs/. Problem: " + ", ".join(mismatch[:4]))
        na, nb = (data[a][common[0]].get("note", ""), data[b][common[0]].get("note", ""))
        check(words(na) >= 3 and words(nb) >= 3 and na.strip().lower() != nb.strip().lower(),
              "Each label has a note saying what is different, and the notes differ",
              'Use `start ... --note "what is different about this setup"`.')
        fa = sum(data[a][t]["passed"] for t in common)
        fb = sum(data[b][t]["passed"] for t in common)
    else:
        fa = fb = -1

    ev_file = ROOT / "EVAL.md"
    text = ev_file.read_text(encoding="utf-8") if ev_file.exists() else ""
    check(bool(text), "EVAL.md exists", "Copy EVAL.template.md to EVAL.md.")
    compared = section(text, "What I compared")
    check(words(compared) >= 25 and (not labs or sum(1 for lab in labs if lab in compared) >= 2),
          "EVAL.md: says what was compared and names both labels (25+ words)",
          "Name the two labels and the one thing that differs.")
    res = section(text, "Results")
    n = len(common)
    check(n >= 4 and f"{fa}/{n}" in res and f"{fb}/{n}" in res,
          f"EVAL.md: the results quote both pass counts ({fa}/{n} and {fb}/{n})" if n >= 4 else "EVAL.md: the results quote both pass counts",
          "Copy the real pass counts from `python bench.py compare`, written like 5/6.")
    check(words(section(text, "Conclusion")) >= 30, "EVAL.md: a conclusion with a decision (30+ words)", "At least 30 words.")
    unsure = section(text, "How sure am I?")
    check(words(unsure) >= 40 and bool(re.search(r"one run|single run|once|small|noise|variance|repeat|sample|luck|chance", unsure, re.I)),
          "EVAL.md: honest about uncertainty (40+ words, mentions noise or too few runs)",
          "One run of six tasks proves little. Say what else could explain the difference.")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
