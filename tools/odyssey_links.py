"""Maintainer tool: mark links to AI Odyssey lessons that are not written yet.

    python tools/odyssey_links.py           add missing marks, remove marks that are no longer needed
    python tools/odyssey_links.py --check   change nothing; fail if a mark is missing or out of date
    python tools/odyssey_links.py --live    also ask GitHub whether a lesson was finished or a link is new (needs network)

tools/odyssey_in_progress.json lists the unfinished lessons and the section of WHILE_YOU_WAIT.md
that replaces each one. When a lesson is finished, delete its line and run this tool.
"""
import concurrent.futures, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODO = json.loads((ROOT / "tools" / "odyssey_in_progress.json").read_text(encoding="utf-8"))
WAIT = ROOT / "WHILE_YOU_WAIT.md"
LINK = re.compile(r"(\]\(https://github\.com/NirajTarway/ai-odyssey/tree/main/([^)#\s]+?)/?\))( \(\[being written[^\]]*\]\([^)]*\)\))?")
anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^## (.+)$", WAIT.read_text(encoding="utf-8"), re.M)}


def marked(md, text):
    home = os.path.relpath(WAIT, md.parent).replace("\\", "/")
    return LINK.sub(lambda m: m[1] + (f" ([being written; read this until then]({home}#{TODO[m[2]]}))" if m[2] in TODO else ""), text)


def main():
    bad = [f"no section '{a}' in WHILE_YOU_WAIT.md" for a in sorted(set(TODO.values()) - anchors)]
    used, changed = set(), 0
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        raw = md.read_bytes().decode("utf-8")
        used |= {m[2] for m in LINK.finditer(raw)}
        new = marked(md, raw)
        if new != raw:
            changed += 1
            if "--check" in sys.argv:
                bad.append(f"{md.relative_to(ROOT).as_posix()}: marks for AI Odyssey links are out of date, run python tools/odyssey_links.py")
            else:
                md.write_bytes(new.encode("utf-8"))
    if "--live" in sys.argv:
        import urllib.request

        def unfinished(path):
            url = f"https://raw.githubusercontent.com/NirajTarway/ai-odyssey/main/{path}/README.md"
            try:
                page = urllib.request.urlopen(url, timeout=30).read().decode("utf-8").lower()
            except OSError as e:
                return str(e)
            return "coming soon" in page or "| planned |" in page  # a lesson, or a module with unwritten lessons

        paths = sorted(used)
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            answers = list(pool.map(unfinished, paths))
        for path, soon in zip(paths, answers):
            if isinstance(soon, str):
                bad.append(f"{path}: {soon}")
            elif soon != (path in TODO):
                bad.append(f"{path}: " + ("is not written yet, add it to the list" if soon else "looks finished, check it and delete it from the list"))
    for b in bad:
        print("FAIL", b)
    print(f"AI Odyssey links: {len(used)} lessons linked, {len(used & set(TODO))} still being written, {changed} files {'to change' if '--check' in sys.argv else 'changed'}, {len(bad)} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
