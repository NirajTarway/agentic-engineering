"""Build practice/index.html from practice/cards/*.json: python tools/build_practice.py

`--check` changes nothing and exits 1 if the page is out of date or a card has a fault (CI uses it).
Standard library only. The formulas are tested with: node practice/test_formulas.mjs
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "practice"
problems = []


def load():
    cards = []
    for f in sorted((P / "cards").glob("m*.json")):
        for n, c in enumerate(json.loads(f.read_text(encoding="utf-8")), 1):
            where = f"{f.name} card {n}"
            if set(c) != {"lesson", "situation", "options", "best", "why"}:
                problems.append(f"{where}: wrong fields {sorted(c)}")
                continue
            if len(c["options"]) != 3 or len(c["why"]) != 3 or c["best"] not in (0, 1, 2) or not all(c["options"] + c["why"] + [c["situation"]]):
                problems.append(f"{where}: needs a situation, three options, three reasons and the best option (0, 1 or 2)")
                continue
            module, number = c["lesson"].lower().split("-")
            home = next(iter(ROOT.glob(f"{module}-*/{number}-*/README.md")), None)
            if home is None or module != f.stem:
                problems.append(f"{where}: lesson {c['lesson']} does not exist, or is in the wrong file")
                continue
            cards.append(c | {"id": f"{c['lesson']}-{n}", "path": home.relative_to(ROOT).as_posix()})
    return cards


def fair(cards):
    """Nobody should be able to guess the best option from its position or its length."""
    n = len(cards)
    for k in range(3):
        if sum(c["best"] == k for c in cards) > n * 0.45:
            problems.append(f"the best option is number {k + 1} too often")
    for name, pick in (("longest", max), ("shortest", min)):
        hits = sum(len(c["options"][c["best"]]) == pick(map(len, c["options"])) for c in cards)
        if hits > n * 0.45:
            problems.append(f"the best option is the {name} one in {hits} of {n} cards")


def main():
    cards = load()
    fair(cards)
    page = (P / "template.html").read_text(encoding="utf-8")
    data = json.dumps(cards, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    for key, value in (("count", str(len(cards))), ("formulas", (P / "formulas.js").read_text(encoding="utf-8").strip()), ("cards", data)):
        page = page.replace(f"%({key})s", value)
    target = P / "index.html"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text(encoding="utf-8") != page:
            problems.append("practice/index.html is out of date, run python tools/build_practice.py")
    elif not problems:
        target.write_text(page, encoding="utf-8", newline="\n")
    for p in problems:
        print("FAIL", p)
    print(f"Practice page: {len(cards)} cards, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
