"""Check script for M01-07. Standard library only (git must be installed).

Run from the lab folder AFTER  python setup_repo.py :   python check.py
It inspects playground/work (your repository) and playground/remote.git (the pretend GitHub).
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import setup_repo as lab  # noqa: E402  (the same constants that built the repository)

PLACEHOLDER = "(write here"
GENERIC = {"wip", "fix", "fixes", "asdf", "update", "updates", "stuff", "changes", "test", "tmp", "misc", "."}


def git(*args: str, git_dir: Path | None = None) -> tuple[int, str]:
    cmd = ["git"]
    if git_dir is not None:
        cmd += ["--git-dir", str(git_dir)]
    cmd += list(args)
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    done = subprocess.run(cmd, cwd=lab.WORK, env=env, capture_output=True, text=True)
    return done.returncode, done.stdout


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return None if not m else m.group(1)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results: list[tuple[bool, str, str]] = []

    def add(ok: bool, name: str, hint: str = "") -> None:
        results.append((bool(ok), name, hint))

    ready = lab.WORK.is_dir() and (lab.WORK / ".git").exists() and lab.REMOTE.is_dir()
    add(ready, "the practice repository exists (playground/work and playground/remote.git)",
        "run python setup_repo.py first")
    if ready:
        has_main = git("rev-parse", "--verify", "main")[0] == 0
        tracked: dict[str, int] = {}
        if has_main:
            for line in git("ls-tree", "-r", "-l", "main")[1].splitlines():
                meta, path = line.split("\t", 1)
                tracked[path] = int(meta.split()[3])

        add(has_main, "branch main exists", "you should have a branch called main")
        _, hits = git("log", "--all", "-S", lab.FAKE_SECRET, "--oneline")
        add(has_main and not hits.strip(), "the fake secret appears in NO commit of any branch",
            "history still contains it; see step 4 (git reset --soft <first commit>) and commit again without .env")
        add(has_main and ".env" not in tracked and not any(p.endswith(".pyc") or "__pycache__" in p for p in tracked),
            "main does not track .env or Python cache files", "remove them from the index: git rm --cached")
        add(has_main and not any(size > 500_000 for size in tracked.values()),
            "main tracks no large data file (> 500 KB)", "data/export.csv should be ignored, not committed")
        gi = git("show", "main:.gitignore")[1] if ".gitignore" in tracked else ""
        lines = {ln.strip().strip("/") for ln in gi.splitlines() if ln.strip() and not ln.startswith("#")}
        add(".env" in lines and ".venv" in lines and any("pycache" in ln or ln.endswith(".pyc") for ln in lines),
            "main has a .gitignore covering .env, .venv and Python caches", "see the lab README, step 3")
        missing = [f for f in lab.FILES if f not in tracked]
        changed = [f for f in lab.FILES if f in tracked
                   and git("show", f"main:{f}")[1].replace("\r\n", "\n") != lab.FILES[f]]
        add(has_main and not missing and not changed, "all project files are kept, with their content unchanged",
            f"missing: {missing or '-'}; changed: {changed or '-'}")

        commits = git("rev-list", "--first-parent", "main")[1].split() if has_main else []
        add(len(commits) >= 4, "main has at least 4 commits (the first plus 3 of your own)", f"found {len(commits)}")
        sizes_ok = True
        subjects: list[str] = []
        for sha in commits[:-1]:
            names = git("show", "--name-only", "--format=", sha)[1].splitlines()
            if len([n for n in names if n.strip()]) > 4:
                sizes_ok = False
            subjects.append(git("show", "-s", "--format=%s", sha)[1].strip())
        add(len(commits) >= 2 and sizes_ok, "each of your commits changes at most 4 files (small steps)",
            "split big commits with git add <file> or git add -p")
        weak = [s for s in subjects if s.lower() in GENERIC or len(s) < 12]
        add(bool(subjects) and not weak and len(set(subjects)) == len(subjects),
            "every commit message is specific (12+ characters, not 'wip', 'fix', ...)", f"weak or repeated: {weak or subjects}")
        emails = git("log", "--all", "--format=%ae")[1].split()
        add(bool(emails) and all(e.endswith("@example.invalid") for e in emails),
            "all commits use the lab's throwaway identity (no personal email)", "do not change user.email in this lab")

        rc, st = git("status", "--porcelain")
        add(rc == 0 and st.strip() == "", "the working folder is clean (nothing uncommitted)",
            st.strip().splitlines()[0] if st.strip() else "")

        rc, url = git("remote", "get-url", "origin")
        add(rc == 0 and Path(url.strip()).resolve() == lab.REMOTE.resolve(),
            "origin points at the pretend GitHub (playground/remote.git)", "git remote -v")
        rc_l, local_main = git("rev-parse", "main")
        rc_r, remote_main = git("rev-parse", "main", git_dir=lab.REMOTE)
        add(rc_l == 0 and rc_r == 0 and local_main == remote_main, "main has been pushed (local main == remote main)",
            "git push -u origin main")
        remote_hits = git("log", "--all", "-S", lab.FAKE_SECRET, "--oneline", git_dir=lab.REMOTE)[1]
        add(rc_r == 0 and not remote_hits.strip(), "the remote repository does not contain the secret either",
            "push only the clean history")

        rc, local_b = git("rev-parse", "add-search")
        rc2, remote_b = git("rev-parse", "add-search", git_dir=lab.REMOTE)
        ahead = git("rev-list", "--count", "main..add-search")[1].strip()
        src_rc, src = git("show", "add-search:src/notes/search.py")
        compiles = False
        if src_rc == 0:
            try:
                compile(src, "search.py", "exec")
                compiles = True
            except SyntaxError:
                compiles = False
        add(rc == 0 and rc2 == 0 and local_b == remote_b and ahead.isdigit() and int(ahead) >= 1 and compiles,
            "branch add-search: pushed, at least 1 commit ahead of main, and adds a valid src/notes/search.py",
            "step 7: git switch -c add-search, add the file, commit, git push -u origin add-search")

    note = ROOT / "SECRET_NOTE.md"
    text = note.read_text(encoding="utf-8") if note.exists() else ""
    body = section(text, "If the key had already been pushed") or ""
    low = body.lower()
    add(bool(body) and PLACEHOLDER not in body and len(re.findall(r"\w+", body)) >= 30
        and ("rotate" in low or "revoke" in low) and "history" in low,
        "SECRET_NOTE.md says what to do if the key had been pushed (30+ words; rotate or revoke; mentions history)",
        "copy SECRET_NOTE.template.md to SECRET_NOTE.md and answer")

    passed = sum(1 for ok, _, _ in results if ok)
    print("M01-07 check\n")
    for ok, name, hint in results:
        print(("  ✔ " if ok else "  ✘ ") + name)
        if not ok and hint:
            print(f"      hint: {hint}")
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
