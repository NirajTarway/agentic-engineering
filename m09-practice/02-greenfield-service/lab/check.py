"""Check script for M09-02. Standard library only (plus git on your PATH).

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "(write here)"
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def read(name: str) -> str:
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=60)


# ---------------------------------------------------------------- live server
class Server:
    def __init__(self, data: Path | None = None):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        cmd = [sys.executable, "-m", "tally.api", "--port", str(self.port)] + (["--data", str(data)] if data else [])
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), PYTHONUNBUFFERED="1")
        self.proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.base = f"http://127.0.0.1:{self.port}"
        self.up = False
        for _ in range(60):
            if self.proc.poll() is not None:
                break
            try:
                urllib.request.urlopen(self.base + "/health", timeout=1).read()
                self.up = True
                break
            except Exception:
                time.sleep(0.25)

    def call(self, path, method="GET", body=None, raw=None):
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        req = urllib.request.Request(self.base + path, data=data, method=method, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return r.status, json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.loads(e.read() or b"null")
            except Exception:
                return e.code, None
        except Exception as e:  # connection reset etc.
            return None, str(e)

    def stop(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        for stream in (self.proc.stdout, self.proc.stderr):
            if stream:
                stream.close()


def api_checks() -> None:
    with tempfile.TemporaryDirectory() as t:
        data = Path(t) / "api.json"
        srv = Server(data)
        try:
            if not check(srv.up, "the server starts: python -m tally.api --port N --data FILE", "it did not answer /health within 15 seconds"):
                for name in ("GET /health and GET /expenses (empty) answer as the contract says",
                             "POST /expenses stores and returns the expense (201)", "every bad POST is a 400 with an error message",
                             "GET /balances works with and without ?people=, and unknown payers are a 400",
                             "unknown paths are 404 and wrong methods are 405, always as JSON",
                             "the server survives all that bad input", "state is saved in --data and survives a restart"):
                    check(False, name, "the server must run first")
                return
            c = srv.call
            check(c("/health") == (200, {"status": "ok"}) and c("/expenses") == (200, {"expenses": []}),
                  "GET /health and GET /expenses (empty) answer as the contract says")
            code, body = c("/expenses", "POST", {"payer": "Asha", "description": "Pizza", "amount_cents": 2400})
            c("/expenses", "POST", {"payer": "Ben", "description": "Bus", "amount_cents": 350})
            code2, listing = c("/expenses")
            check(code == 201 and isinstance(body, dict) and body.get("amount_cents") == 2400 and code2 == 200
                  and [e.get("payer") for e in listing.get("expenses", [])] == ["Asha", "Ben"],
                  "POST /expenses stores and returns the expense (201)", f"got {code} {body}")
            bad = [
                ({"description": "x", "amount_cents": 5}, "missing payer"),
                ({"payer": "A", "description": "x", "amount_cents": "5"}, "string amount"),
                ({"payer": "A", "description": "x", "amount_cents": 5.5}, "float amount"),
                ({"payer": "A", "description": "x", "amount_cents": True}, "boolean amount"),
                ({"payer": "  ", "description": "x", "amount_cents": 5}, "blank payer"),
                ({"payer": "A", "description": "x", "amount_cents": 0}, "zero amount"),
                ({"payer": "A", "description": "x", "amount_cents": -5}, "negative amount"),
                ({"payer": 1, "description": "x", "amount_cents": 5}, "payer not text"),
                ([1, 2], "body not an object"),
            ]
            wrong = [why for body_, why in bad if not ((r := c("/expenses", "POST", body_))[0] == 400 and isinstance(r[1], dict) and r[1].get("error"))]
            r = c("/expenses", "POST", raw=b"{not json")
            if not (r[0] == 400 and isinstance(r[1], dict) and r[1].get("error")):
                wrong.append("invalid JSON")
            check(not wrong, "every bad POST is a 400 with an error message", "wrong: " + ", ".join(wrong))
            r1 = c("/balances?people=Asha,Ben")
            r2 = c("/balances")
            r3 = c("/balances?people=Asha")
            r4 = c("/balances?people=")
            ok = (r1[0] == 200 and r1[1] == {"balances": {"Asha": 1025, "Ben": -1025}} and r2[0] == 200 and r2[1] == r1[1]
                  and r3[0] == 400 and r3[1].get("error") and r4[0] == 400)
            check(ok, "GET /balances works with and without ?people=, and unknown payers are a 400", f"got {r1} / {r2} / {r3} / {r4}")
            n1, n2, n3 = c("/nope"), c("/expenses", "DELETE"), c("/health", "POST", {})
            check(n1 == (404, {"error": "not found"}) and n2 == (405, {"error": "method not allowed"}) and n3[0] == 405 and isinstance(n3[1], dict),
                  "unknown paths are 404 and wrong methods are 405, always as JSON", f"got {n1} {n2} {n3}")
            check(srv.proc.poll() is None and c("/health")[0] == 200, "the server survives all that bad input", "it crashed or stopped answering")
            saved = json.loads(data.read_text(encoding="utf-8")) if data.exists() else None
            srv.stop()
            srv2 = Server(data)
            try:
                r = srv2.call("/expenses") if srv2.up else (None, None)
                check(isinstance(saved, list) and len(saved) == 2 and r[0] == 200 and [e["payer"] for e in r[1]["expenses"]] == ["Asha", "Ben"],
                      "state is saved in --data and survives a restart", f"file: {saved!r}; after restart: {r}")
            finally:
                srv2.stop()
        finally:
            if srv.proc.poll() is None:
                srv.stop()


def main() -> int:
    contract_ok = "tally.api --port" in read("CONTRACT.md")
    check(contract_ok, "CONTRACT.md is intact", "restore it; it is the customer's contract")

    # ---- the artifacts you own
    spec = read("SPEC.md")
    secs = ["Goal", "Scope", "Decisions", "Non-goals", "Acceptance"]
    thin = [s for s in secs if words(section(spec, s)) < 15]
    check(bool(spec.strip()) and PLACEHOLDER not in spec and not thin, "SPEC.md is written: Goal, Scope, Decisions, Non-goals, Acceptance",
          ("thin: " + ", ".join(thin)) if thin else "copy SPEC.template.md to SPEC.md and fill it in")
    acc = section(spec, "Acceptance")
    check(len(re.findall(r"^\s*\d+[.)]\s+\S", acc, re.M)) >= 6 and all(w in spec for w in ("/health", "/expenses", "/balances")),
          "SPEC.md has 6+ numbered acceptance checks and names the three endpoints")
    tasks = read("TASKS.md")
    boxes = re.findall(r"^\s*-\s*\[( |x|X)\]\s*(\S.*)$", tasks, re.M)
    check(len(boxes) >= 4 and all(b[0].lower() == "x" for b in boxes) and PLACEHOLDER not in tasks,
          "TASKS.md has 4+ tasks, all done [x]", f"found {len(boxes)} tasks, {sum(1 for b in boxes if b[0] == ' ')} not done")
    ag = read("AGENTS.md")
    check(bool(ag.strip()) and PLACEHOLDER not in ag and all(words(section(ag, s)) >= 12 for s in ("Commands", "Conventions", "Boundaries"))
          and re.search(r"pytest", section(ag, "Commands")) is not None,
          "AGENTS.md has Commands (with the test command), Conventions and Boundaries", "copy AGENTS.template.md and fill it in")

    # ---- the service, through HTTP
    api_checks()

    # ---- tests of your own
    tests = list((ROOT / "tests").glob("test_api*.py"))
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"),
                        "--rootdir", str(ROOT), "tests"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    n_api_tests = sum(len(re.findall(r"^def test_|^    def test_", f.read_text(encoding="utf-8"), re.M)) for f in tests)
    check(p.returncode == 0 and n_api_tests >= 6, f"pytest passes and tests/test_api*.py holds 6+ tests of your own (found {n_api_tests})",
          (p.stdout.strip().splitlines() or [""])[-1])

    # ---- CI
    ci = read(".github/workflows/ci.yml") or next((x.read_text(encoding="utf-8") for x in (ROOT / ".github" / "workflows").glob("*.y*ml")), "") \
        if (ROOT / ".github" / "workflows").exists() else ""
    ok = (re.search(r"^on:", ci, re.M) and re.search(r"pull_request\b(?!_target)|push", ci) and re.search(r"permissions:\s*\n\s+contents:\s*read", ci)
          and "pytest" in ci and "pull_request_target" not in ci and "secrets." not in ci and "timeout-minutes" in ci)
    check(ok, "a CI workflow runs pytest on push or pull_request, with contents: read, a timeout, no secrets",
          "put it in .github/workflows/ci.yml; look up the current action versions")

    # ---- git: history, test-first, tag, notes
    top = git("rev-parse", "--show-toplevel")
    own_repo = top.returncode == 0 and Path(top.stdout.strip()).resolve() == ROOT
    check(own_repo, "this lab folder is its own git repository", "run: git init -b main   (and commit as you go)")
    if own_repo:
        log = git("log", "--format=%H", "--reverse").stdout.split()
        check(len(log) >= 4, f"at least 4 commits (found {len(log)})", "commit each finished task")

        def first_commit(path: str) -> int | None:
            r = git("log", "--format=%H", "--reverse", "--diff-filter=A", "--", path).stdout.split()
            return log.index(r[0]) if r and r[0] in log else None

        t_idx = min([i for i in (first_commit(f"tests/{f.name}") for f in tests) if i is not None], default=None)
        a_idx = first_commit("src/tally/api.py")
        check(t_idx is not None and a_idx is not None and t_idx < a_idx, "test-first: the API tests were committed before src/tally/api.py",
              f"tests in commit #{t_idx}, api.py in commit #{a_idx} (counting from 0)")
        tags = [x for x in git("tag", "--list", "v*").stdout.split() if re.fullmatch(r"v\d+\.\d+\.\d+", x)]
        check(bool(tags), "a version tag like v0.1.0 exists", "git tag -a v0.1.0 -m 'first release'")
        notes_ok = False
        if tags:
            shown = git("show", f"{tags[-1]}:RELEASE_NOTES.md")
            notes_ok = shown.returncode == 0 and PLACEHOLDER not in shown.stdout and tags[-1].lstrip("v") in shown.stdout \
                and len(re.findall(r"^\s*[-*]\s+\S", shown.stdout, re.M)) >= 3
        check(notes_ok, "the tagged commit contains RELEASE_NOTES.md naming the version, with 3+ bullet points", "commit the notes before you tag")
        st = git("status", "--porcelain").stdout.strip()
        check(st == "", "the working tree is clean at the end (everything committed)", st[:120])
    else:
        for name in ("at least 4 commits", "test-first: the API tests were committed before src/tally/api.py", "a version tag like v0.1.0 exists",
                     "the tagged commit contains RELEASE_NOTES.md naming the version, with 3+ bullet points", "the working tree is clean at the end (everything committed)"):
            check(False, name, "needs its own git repository")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
