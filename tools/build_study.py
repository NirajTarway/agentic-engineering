"""Build the study tools FROM the lessons: python tools/build_study.py   (the same file is in both courses)

  study/README.md            learning map: study/src/map.md + a table of all lessons
  study/decision-guides.md   study/src/decision-guides.md with links
  study/interview/*.md       study/scenarios/*.json + the quiz questions of the lessons
  study/cards.html           the same questions as flashcards (page: study/src/cards.template.html, logic: study/src/cards.js)
  study/sheets/*.html        two printed pages per module
  the "practise" lines at the end of each lesson; AI Engineering also gets GLOSSARY.md and <lesson>/lab.ipynb

Never edit these by hand. `--check` changes nothing and exits 1 if something is out of date (CI uses it).
Standard library only.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AI = (ROOT / "e01-foundations").exists()
COURSE, REPO, LETTER = ("AI Engineering", "ai-engineering", "e") if AI else ("Agentic Engineering", "agentic-engineering", "m")
STUDY = ROOT / "study"
NO_LAB_NOTEBOOK = {"E10-08"}  # needs PyTorch; its finetune.ipynb is the part for Colab
GITHUB = f"https://github.com/NirajTarway/{REPO}"
COLAB = f"https://colab.research.google.com/github/NirajTarway/{REPO}/blob/main/"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
CHECK = "--check" in sys.argv
problems, stale = [], []


def read(p):
    return p.read_bytes().decode("utf-8").replace("\r\n", "\n")


def put(path, text):
    if path.exists() and read(path) == text:
        return
    stale.append(path.relative_to(ROOT).as_posix())
    if not CHECK:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def section(md, name):
    m = re.search(rf"^## (?:{name})[^\n]*\n(.*?)(?=^## |^<details>|^---$|\Z)", md, re.M | re.S)
    return m[1].strip() if m else ""


def items(text):
    """Bullets or numbered points, wrapped lines joined."""
    return [" ".join(m.split()) for m in re.findall(r"^(?:[-*]|\d+\.) (.*(?:\n(?!\s*\n|[-*] |\d+\. )[ ]*\S.*)*)", text, re.M)]


def plain(t):
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"\*\*(.+?)\*\*", r"\1", t)


def first_sentence(t):
    m = re.match(r"(.+?[.!?])(?=\s+[A-Z*`(\"]|$)", t)
    return m[1] if m else t


def rich(t):
    t = html.escape(plain(t), quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)


class Lesson:
    def __init__(self, folder):
        self.dir, self.path = folder, folder.relative_to(ROOT).as_posix()
        self.md = read(folder / "README.md")
        self.id, self.title = re.match(r"# (\w\d\d-\d\d):? (.*)", self.md).groups()
        t = re.search(r"\*\*Time:\*\* ([^·|\n]+)|^\| \*\*Time\*\* \| ([^|\n]+) \|", self.md, re.M)
        self.time = (t[1] or t[2]).strip().removeprefix("about ")
        goals = re.findall(r"^> - (.*)$", self.md, re.M)
        if not goals:
            goals = [g.strip() for g in re.search(r"^\| \*\*Objectives\*\* \| (.*) \|$", self.md, re.M)[1].split(";")]
        self.goals = goals
        self.key = items(section(self.md, "Summary"))
        self.mistakes = items(section(self.md, "Common mistakes"))
        ask = section(read(folder / "exercises.md"), "Self-check")
        answers = next(p for p in (folder / "solutions.md", folder / "lab" / "solutions.md") if p.exists())
        told = section(read(answers), "Quiz answers|Self-check")
        self.quiz = list(zip(items(ask), items(told)))
        if not self.quiz or len(items(ask)) != len(items(told)):
            problems.append(f"{self.id}: {len(items(ask))} quiz questions and {len(items(told))} answers")
        if not self.key or not self.mistakes:
            problems.append(f"{self.id}: no key takeaways or no common mistakes found")


modules = []  # (folder, code, title, [Lesson])
for folder in sorted(ROOT.glob(LETTER + "[01][0-9]-*")):
    found = [Lesson(p.parent) for p in sorted(folder.glob("[0-9][0-9]-*/README.md")) if (p.parent / "lab").is_dir()]  # the handbook has chapters, not lessons
    title = re.match(r"# (.*)", read(folder / "README.md"))[1]
    if found:
        modules.append((folder, folder.name[:3], re.sub(r"^\w\d\d:? ", "", title), found))
lessons = {les.id: les for *_, found in modules for les in found}


def linked(text, up):
    """Turn lesson codes such as E04-01 into links (not in diagrams, code or existing links)."""
    def one(m):
        if m[1] is None:
            return m[0]
        if m[1] not in lessons:
            problems.append(f"unknown lesson {m[1]}")
            return m[0]
        return f"[{m[1]}]({up}{lessons[m[1]].path}/README.md)"
    return re.sub(rf"```.*?```|`[^`]*`|\[[^\]]*\]\([^)]*\)|\b({LETTER.upper()}\d\d-\d\d)\b", one, text, flags=re.S)


# ---- the map and the guides
def build_map():
    rows = []
    for folder, code, title, found in modules:
        rows += [f"\n### {code.upper()} {title}\n", "| Lesson | | Time | After it you can |", "|---|---|---|---|"]
        rows += [f"| [{x.id}](../{x.path}/README.md) | {x.title} | {x.time} | {plain(x.goals[0]).rstrip('.')} |" for x in found]
        pdf = f"{GITHUB}/releases/latest/download/{code}.pdf"
        rows.append(f"\nRevise: [interview questions](interview/{code}.md) · [revision sheet (PDF)]({pdf})")
    note = "<!-- made by tools/build_study.py from study/src/map.md and the lessons: do not edit here -->\n"
    put(STUDY / "README.md", note + linked(read(STUDY / "src" / "map.md"), "../").replace("@@LESSONS@@", "\n".join(rows).strip()))
    note = "<!-- made by tools/build_study.py from study/src/decision-guides.md: do not edit here -->\n"
    put(STUDY / "decision-guides.md", note + linked(read(STUDY / "src" / "decision-guides.md"), "../"))


# ---- questions
def scenarios(code):
    path = STUDY / "scenarios" / f"{code}.json"
    cards = json.loads(read(path)) if path.exists() else []
    if len(cards) < 5:
        problems.append(f"{code}: only {len(cards)} interview scenarios, at least 5 are needed")
    seen = set()
    for c in cards:
        where = f"{code}: {c.get('question', '')[:40]}"
        if set(c) != {"lesson", "question", "tests", "strong", "weak", "follow"} or not all(c.values()):
            problems.append(f"{where}: wrong or empty fields")
        if c["lesson"] not in lessons or c["lesson"][:3].lower() != code:
            problems.append(f"{where}: unknown lesson {c['lesson']}")
        if not 4 <= len(c["strong"]) <= 6 or len(c["question"].split()) > 60 or c["question"] in seen:
            problems.append(f"{where}: 4 to 6 points, at most 60 words, no question twice")
        seen.add(c["question"])
    return cards


def build_questions():
    deck = []
    for folder, code, title, found in modules:
        cards = scenarios(code)
        out = [f"# Interview questions: {code.upper()} {title}", "",
               "<!-- made by tools/build_study.py: scenarios from study/scenarios, quick recall from the lessons. Do not edit here -->", "",
               "Answer **aloud** before you open an answer. Two minutes per question: the situation in one sentence, your decision, the reasons, and how you would check it. "
               "The best answers use a number or a surprise from your own lab. The points are one good answer, not the only one.", "", "## Situations"]
        for n, c in enumerate(cards, 1):
            les = lessons[c["lesson"]]
            out += ["", f"### {n}. {c['question']}", "", f"*They want to know: {c['tests']}*", "", "<details>", "<summary>A strong answer</summary>", "",
                    *[f"- {p}" for p in c["strong"]], "", f"**A weak answer:** {c['weak']}", "", f"**They may ask next:** {c['follow']}", "",
                    f"Lesson: [{les.id} {les.title}](../../{les.path}/README.md)", "", "</details>"]
            deck.append({"id": f"{code}-s-{c['question'][:40]}", "m": code.upper(), "kind": "situation", "lesson": f"{les.id} {les.title}", "q": rich(c["question"]), "tests": rich(c["tests"]),
                         "a": "<ul>" + "".join(f"<li>{rich(p)}</li>" for p in c["strong"]) + f"</ul><p><strong>Weak:</strong> {rich(c['weak'])}</p><p><strong>Next question:</strong> {rich(c['follow'])}</p>"})
        out += ["", "## Quick recall", ""]
        for les in found:
            out += ["", f"**[{les.id} {les.title}](../../{les.path}/README.md)**", ""]
            for q, a in les.quiz:
                q, a = plain(q), plain(a)
                out += [f"<details><summary>{rich(q)}</summary>", "", a, "", "</details>"]
                deck.append({"id": f"{les.id}-{q[:40]}", "m": code.upper(), "kind": "recall", "lesson": f"{les.id} {les.title}", "q": rich(q), "a": f"<p>{rich(a)}</p>"})
        out += ["", "---", f"[Learning map](../README.md) · [Flashcards](../cards.html) (download the file and open it) · [Module {code.upper()}](../../{folder.name}/README.md)", ""]
        put(STUDY / "interview" / f"{code}.md", "\n".join(out))
    if len({c["id"] for c in deck}) != len(deck):
        problems.append("two flashcards have the same id")
    page = read(STUDY / "src" / "cards.template.html").replace("@@COURSE@@", COURSE).replace("@@KEY@@", REPO + "-cards-1")
    page = page.replace("@@LOGIC@@", re.sub(r"^export ", "", read(STUDY / "src" / "cards.js"), flags=re.M))
    put(STUDY / "cards.html", page.replace("@@CARDS@@", json.dumps(deck, ensure_ascii=False).replace("</", "<\\/")))
    return deck


# ---- one or two pages per module
SHEET = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>%s</title><style>
@page{size:A4;margin:11mm 12mm}*{box-sizing:border-box}body{font:%spt/1.33 "Segoe UI","Liberation Sans",Arial,sans-serif;color:#1d2939;margin:0 auto;max-width:186mm}
h1{font-size:1.75em;margin:0 0 .1em;color:#0b4a6f}header p{margin:0 0 .7em;color:#475467}.cols{columns:2;column-gap:7mm}section{break-inside:avoid;margin:0 0 .75em}
h2{font-size:1.08em;margin:0 0 .2em;color:#0b4a6f;border-bottom:1.5px solid #f79009}ul,ol{margin:.2em 0;padding-left:1.25em}li{margin:.12em 0}p{margin:.2em 0}
.no{color:#912018}code{background:#f2f4f7;border-radius:3px;padding:0 .2em}.ask{background:#f2f7fb;border:1px solid #b9d3e6;border-radius:6px;padding:.4em .7em}
@media screen{body{padding:12mm;font-size:11pt}}</style></head><body>
<header><h1>%s</h1><p>%s · revision sheet · cover a line, say it aloud, then look</p></header><div class="cols">
%s
</div></body></html>
"""


def build_sheets():
    for _, code, title, found in modules:
        parts = []
        for les in found:
            points = "".join(f"<li>{rich(p)}</li>" for p in les.key[:5])
            parts.append(f"<section><h2>{les.id} {rich(les.title)}</h2><ul>{points}</ul><p class=\"no\">Avoid: {rich(first_sentence(les.mistakes[0]))}</p></section>")
        ask = "".join(f"<li>{rich(c['question'])}</li>" for c in json.loads(read(STUDY / "scenarios" / f"{code}.json"))[:5])
        parts.append(f"<section class=\"ask\"><h2>Can you answer these?</h2><ol>{ask}</ol><p>Answers: study/interview/{code}.md</p></section>")
        name = f"{code.upper()} {title}"
        long = sum(len(p) for p in parts) > 8500
        put(STUDY / "sheets" / f"{code}.html", SHEET % (html.escape(name), "8" if long else "9.2", html.escape(name), COURSE, "\n".join(parts)))


# ---- glossary (the other course has a written one)
def build_glossary():
    terms = {}
    for les in lessons.values():
        for t in items(section(les.md, "Concepts")):
            m = re.match(r"\*\*(.+?):?\*\*:?\s*(.+)", t)
            if not m:
                continue
            name = plain(m[1]).rstrip(":. ")
            entry = terms.setdefault(name.lower(), [name, first_sentence(plain(m[2])), []])
            entry[2].append(les)
    rows = [f"| **{n[0].upper() + n[1:]}** | {(d[0].upper() + d[1:]).replace('|', chr(92) + '|')} | " + ", ".join(f"[{x.id}]({x.path}/README.md)" for x in where) + " |"
            for _, (n, d, where) in sorted(terms.items(), key=lambda kv: re.sub(r"\W", "", kv[0]))]
    put(ROOT / "GLOSSARY.md", f"# Glossary\n\n<!-- made by tools/build_study.py from the \"Concepts\" of the lessons: do not edit here -->\n\n{len(rows)} terms, each with the lesson that explains it. A term in two lessons has the words of the first one.\n\n| Term | In short | Lesson |\n|---|---|---|\n" + "\n".join(rows) + "\n")


# ---- the lab as a notebook for the browser
def lab_notebook(les):
    e10, files = les.id.startswith("E10"), []
    for f in sorted((f for f in (les.dir / "solution").iterdir() if f.is_file()), key=lambda f: f.name.lower()):  # the same order on Linux and Windows
        start = les.dir / "lab" / f.name
        if not start.exists():
            start = les.dir / "lab" / f"{f.stem}.template{f.suffix}"
        files.append((f.name, read(start)))
    steps = section(read(les.dir / "lab" / "README.md"), "Steps")
    goal = re.search(r"^\*\*Goal:\*\* (.*)$", read(les.dir / "lab" / "README.md"), re.M)[1]
    cells = [("markdown", f"""# Lab {les.id} in the browser: {les.title}

[![Open in Colab]({BADGE})]({COLAB}{les.path}/lab.ipynb) · [Lesson](README.md) · [Lab on your own computer](lab/README.md)

**Goal:** {goal}

Read the lesson first. Then run the cells from top to bottom. **You** write the code: the starter fails on purpose. This notebook is the same lab as in the folder `lab/`, only without an installation.

**Colab forgets your files when the session ends.** The last cell downloads your work.""")]
    env = '''

# This lab needs packages. They get an environment of their own, apart from Colab's.
PY = ".venv/bin/python" if os.name != "nt" else ".venv/Scripts/python.exe"
if not os.path.exists(PY):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "uv"], check=True)
    subprocess.run([sys.executable, "-m", "uv", "venv", "-q", ".venv"], check=True)
    subprocess.run([sys.executable, "-m", "uv", "pip", "install", "-q", "--python", PY, "-r", "requirements.txt"], check=True)
print("ready")''' if e10 else '\nPY = sys.executable\nprint("ready")'
    cells.append(("code", f'''import os, pathlib, shutil, subprocess, sys

if pathlib.Path.cwd().name != "my-lab":
    source = pathlib.Path("lab")  # if you cloned the course, the lab is next to this notebook
    if not (source / "check.py").exists():
        if not pathlib.Path("course").exists():
            subprocess.run(["git", "clone", "-q", "--depth", "1", "{GITHUB}", "course"], check=True)
        source = pathlib.Path("course/{les.path}/lab")
    if not pathlib.Path("my-lab").exists():
        shutil.copytree(source, "my-lab", ignore=shutil.ignore_patterns("__pycache__", ".venv"))
    os.chdir("my-lab")  # your own copy
{env}'''))
    cells.append(("code", "!\"{PY}\" check.py  # red on purpose"))
    cells.append(("markdown", f"## Steps\n\n{steps}\n\n**Here in the notebook:** edit the cell{'s' if len(files) > 1 else ''} below and run {'them' if len(files) > 1 else 'it'} to save the file, then run the check. The given files are in the folder view on the left, under `my-lab`."))
    for name, text in files:
        cells.append(("code", f"%%writefile {name}\n{text.rstrip()}\n"))
        cells.append(("code", "!\"{PY}\" check.py"))
    cells.append(("markdown", f"## Say it aloud\n\nGreen? Then explain in two minutes, without looking, what you built and what surprised you. Then try the [questions of this module]({GITHUB}/blob/main/study/interview/{les.id[:3].lower()}.md), the [exercises]({GITHUB}/blob/main/{les.path}/exercises.md) and, last, the [solutions]({GITHUB}/blob/main/{les.path}/solutions.md)."))
    keep = ", ".join(repr(n) for n, _ in files)
    cells.append(("code", f'''# Take your work with you (in Colab: a download)
import zipfile
with zipfile.ZipFile("{les.id}-my-work.zip", "w") as z:
    for name in [{keep}]:
        z.write(name)
try:
    from google.colab import files
    files.download("{les.id}-my-work.zip")
except ImportError:
    print("saved in", os.getcwd())'''))
    nb = {"cells": [{"cell_type": k, "id": f"c{i:02d}", "metadata": {}, "source": s.splitlines(True), **({"execution_count": None, "outputs": []} if k == "code" else {})}
                    for i, (k, s) in enumerate(cells)],
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
    put(les.dir / "lab.ipynb", json.dumps(nb, indent=1, ensure_ascii=False) + "\n")


# ---- one line at the end of each lesson
def practise(les):
    code = les.id[:3].lower()
    line = f"**Say it aloud:** [interview questions for {code.upper()}](../../study/interview/{code}.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))"
    if AI and les.id not in NO_LAB_NOTEBOOK:
        line = f"**Lab in the browser, nothing to install:** [![Open in Colab]({BADGE})]({COLAB}{les.path}/lab.ipynb)\n\n" + line
    block = f"<!-- practise: made by tools/build_study.py -->\n{line}\n<!-- end practise -->"
    md = re.sub(r"\n*<!-- practise: made by.*?<!-- end practise -->\n*", "\n\n", les.md, flags=re.S)
    if AI:
        new = md.replace("\n## Further reading", f"\n{block}\n\n## Further reading", 1)
    else:
        new = md.rstrip() + f"\n\n{block}\n"
    if block not in new:
        problems.append(f"{les.id}: no place for the practise lines")
    put(les.dir / "README.md", new)


build_map()
cards = build_questions()
build_sheets()
for les in lessons.values():
    practise(les)
    if AI and les.id not in NO_LAB_NOTEBOOK:
        lab_notebook(les)
if AI:
    build_glossary()
for p in problems:
    print("FAIL", p)
if CHECK and stale:
    print("Out of date, run python tools/build_study.py:", ", ".join(stale[:12]), "..." if len(stale) > 12 else "")
situations = sum(c["kind"] == "situation" for c in cards)
print(f"{len(modules)} modules, {len(lessons)} lessons, {situations} situations, {len(cards) - situations} quiz questions; {len(stale)} files {'out of date' if CHECK else 'written'}, {len(problems)} problems")
sys.exit(1 if problems or CHECK and stale else 0)
