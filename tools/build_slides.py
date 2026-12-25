"""Build an HTML deck from each outline in facilitator/slides/*.md: python tools/build_slides.py

A diagram in a lesson becomes a slide after that lesson's slide. Never edit the .html by hand.
`--check` changes nothing and exits 1 if a deck is out of date (CI uses it). Standard library only.
"""
import html, itertools, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "facilitator" / "slides"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.esm.min.mjs"
PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><style>
*{box-sizing:border-box}html,body{margin:0;height:100%%;background:#101828;font-family:"Segoe UI",system-ui,sans-serif;color:#1d2939}
.s{display:none;position:absolute;inset:0;padding:5vh 7vw 9vh;background:#fff;flex-direction:column;justify-content:center;overflow:hidden}
.s.on{display:flex}.s:has(.dia){padding:3vh 2vw 7vh}.s h1{font-size:2.1em;margin:.1em 0;color:#0b4a6f}.s h2{font-size:1.35em;margin:0 0 .7em;color:#0b4a6f;border-bottom:3px solid #f79009;padding-bottom:.2em}
.b{font-size:1em;line-height:1.45}.b p{margin:.45em 0}.b li{margin:.38em 0}.tag{color:#b54708;font-weight:600;font-size:.72em;letter-spacing:.04em}
.title{background:#0b4a6f}.title h1,.title .b,.title .tag{color:#fff}code{background:#f2f4f7;padding:.05em .3em;border-radius:4px;font-size:.92em}
.title code{color:#0b4a6f}.dia{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}.dia svg{width:100%%;height:100%%;max-width:100%%!important}.dia pre{font-size:.6em;overflow:auto;max-height:100%%}
#bar{position:fixed;bottom:0;left:0;right:0;padding:.5em 1em;font-size:14px;color:#475467;display:flex;justify-content:space-between;z-index:5}
#notes{display:none;position:fixed;left:0;right:0;bottom:0;max-height:40vh;overflow:auto;background:#fffaeb;border-top:3px solid #f79009;padding:1em 7vw 2.5em;font-size:17px;line-height:1.45;z-index:4}
body.n #notes{display:block}body:has(.title.on) #bar{color:#d1e9ff}.note{display:none}
@media print{@page{size:13.33in 7.5in;margin:0}html,body{height:auto;background:#fff}.s{display:flex;position:relative;inset:auto;height:7.5in;page-break-after:always}#bar,#notes{display:none!important}}
</style></head><body>
%(slides)s
<div id="notes" aria-live="polite"></div>
<div id="bar"><span>%(title)s</span><span>arrows: move &nbsp; N: notes &nbsp; <span id="num"></span></span></div>
<script type="module">
const S=[...document.querySelectorAll('.s')];let i=Math.min(Math.max((parseInt(location.hash.slice(1))||1)-1,0),S.length-1);
function fit(s){const b=s.querySelector('.b');if(!b)return;let z=Math.min(34,Math.max(18,innerWidth/42));s.style.fontSize=z+'px';while(z>11&&s.scrollHeight>s.clientHeight+1){z-=1;s.style.fontSize=z+'px'}}
function show(k){i=Math.min(Math.max(k,0),S.length-1);S.forEach((s,j)=>s.classList.toggle('on',j===i));fit(S[i]);const n=S[i].querySelector('.note');document.getElementById('notes').innerHTML=n?n.innerHTML:'<em>No notes for this slide.</em>';document.getElementById('num').textContent=(i+1)+' / '+S.length;history.replaceState(null,'','#'+(i+1))}
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key))show(i+1);else if(['ArrowLeft','PageUp'].includes(e.key))show(i-1);else if(e.key==='Home')show(0);else if(e.key==='End')show(S.length-1);else if(e.key==='n'||e.key==='N')document.body.classList.toggle('n');else return;e.preventDefault()});
addEventListener('click',e=>{if(e.target.closest('#notes,a'))return;show(i+(e.clientX<innerWidth/4?-1:1))});addEventListener('resize',()=>show(i));addEventListener('hashchange',()=>show((parseInt(location.hash.slice(1))||1)-1));
addEventListener('beforeprint',()=>S.forEach(s=>{s.style.fontSize='22px'}));show(i);
try{const m=(await import('%(mermaid)s')).default;m.initialize({startOnLoad:false,theme:'neutral',flowchart:{useMaxWidth:true}});let k=0;for(const d of document.querySelectorAll('.dia')){const src=d.querySelector('pre').textContent,turn=src.replace(/^(\s*flowchart )(\w+)/,(x,a,b)=>a+(b==='LR'?'TB':'LR'));let best=null;for(const v of new Set([src,turn])){const g=(await m.render('m'+(k++),v)).svg,b=g.match(/viewBox="\S+ \S+ (\S+) (\S+)"/),z=b?Math.min(1.75/b[1],.8/b[2]):0;if(!best||z>best.z*1.15)best={z,g}}d.innerHTML=best.g}document.body.dataset.diagrams=k}
catch(e){console.warn('Diagrams need an internet connection; showing their text instead.',e)}
</script></body></html>
"""


def inline(t):
    t = html.escape(t.strip(), quote=False)
    keep = []
    t = re.sub(r"`([^`]+)`", lambda m: keep.append(m.group(1)) or f"\x00{len(keep) - 1}\x00", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub("\x00(\\d+)\x00", lambda m: f"<code>{keep[int(m.group(1))]}</code>", t)


def ul(xs, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in xs) + f"</{tag}>"


def ps(xs):
    return "".join(f"<p>{inline(x)}</p>" for x in xs)


def slide(tag, title, body, note="", kind=""):
    n = f'<div class="note">{note}</div>' if note else ""
    head = f"<h1>{inline(title)}</h1>" if kind else f"<h2>{inline(title)}</h2>"
    return f'<section class="s {kind}"><div class="tag">{inline(tag)}</div>{head}{body}{n}</section>'


def outline(path):
    """Slides are separated by ---, speaker notes are HTML comments, bodies are paragraphs and bullets."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").split("---\n", 2)[2]
    deck_title, out = "", []
    for raw in re.split(r"^---$", text, flags=re.M):
        notes = [" ".join(n.split()) for n in re.findall(r"<!--(.*?)-->", raw, re.S)]
        raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S).strip()
        m = re.match(r"(#+) (.*)", raw)
        if not m:
            raise SystemExit(f"{path.name}: a slide has no heading: {raw[:60]!r}")
        first = not deck_title
        deck_title = deck_title or m.group(2)
        out.append(slide(COURSE if first else deck_title, m.group(2), f'<div class="b">{blocks(raw[m.end():])}</div>', ps(notes), "title" if first else ""))
        lid = re.match(r"M(\d\d)-(\d\d)", m.group(2))
        for readme in ROOT.glob(f"m{lid[1]}-*/{lid[2]}-*/README.md") if lid else ():
            for caption, dia in re.findall(r"### The picture\n\n(.*?)\n\n```mermaid\n(.*?)```", readme.read_text(encoding="utf-8").replace("\r\n", "\n"), re.S):
                out.append(slide(lid[0], "The picture", f'<div class="dia"><pre>{html.escape(dia, quote=False)}</pre></div>', ps([caption, "Ask someone to walk through it with an example of their own."])))
    return deck_title, out


def blocks(text):
    out = []
    for kind, lines in itertools.groupby((x for x in text.splitlines() if x.strip()), key=lambda x: "ul" if x.startswith("- ") else "ol" if re.match(r"\d+\. ", x) else "p"):
        lines = [re.sub(r"^(- |\d+\. )", "", x) for x in lines]
        out.append(ps(lines) if kind == "p" else ul(lines, kind))
    return "".join(out)


COURSE = "Agentic Engineering"


def main():
    check, stale, n = "--check" in sys.argv, [], 0
    for path in sorted(OUT.glob("*.md")):
        title, slides = outline(path)
        put(path.with_suffix(".html"), PAGE % {"title": html.escape(title), "slides": "\n".join(slides), "mermaid": MERMAID}, check, stale)
        n += 1
    if stale:
        print("Out of date, run python tools/build_slides.py:", ", ".join(stale))
        return 1
    print(f"{n} decks {'are up to date' if check else 'built'}")
    return 0


def put(path, text, check, stale):
    old = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None
    if old != text:
        if check:
            stale.append(path.name)
        else:
            path.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.exit(main())
