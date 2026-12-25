"""Check script for M07-04. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import make_db  # noqa: E402

PLACEHOLDER = "(write here)"
DB = ROOT / "data" / "tally.db"
REAL_STRINGS = ["Café", "Groceries, weekly", "8123", "5"]

PROTECTED = {
    "mcp_sqlite_server.py": "bf93b4bc1da5ffe1b6530bb098e558cd132ee964240f3249fc108c389b722597",
    "make_db.py": "65f180da06da6c2b4658d772ef80bdef460e400d8ea3eb82495dbe6a8641ceaa",
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def count_rows() -> int:
    con = sqlite3.connect(DB)
    try:
        return con.execute("SELECT count(*) FROM expenses").fetchone()[0]
    finally:
        con.close()


def session() -> dict:
    """Talk to the server like a client would; return what happened."""
    out: dict = {}
    p = subprocess.Popen([sys.executable, str(ROOT / "mcp_sqlite_server.py"), str(DB)], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8")

    def rpc(msg: dict) -> dict:
        assert p.stdin and p.stdout
        p.stdin.write(json.dumps(msg) + "\n")
        p.stdin.flush()
        return json.loads(p.stdout.readline())

    try:
        out["init"] = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}})
        out["tools"] = rpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]

        def call(i: int, sql: str) -> dict:
            return rpc({"jsonrpc": "2.0", "id": i, "method": "tools/call",
                        "params": {"name": "query", "arguments": {"sql": sql}}})["result"]

        out["count"] = call(3, "SELECT count(*) FROM expenses")
        out["delete"] = call(4, "DELETE FROM expenses")
        out["two"] = call(5, "SELECT 1; DROP TABLE expenses")
        out["cte"] = call(6, "WITH t AS (SELECT 1) INSERT INTO expenses(payer,description,amount_cents,spent_on) VALUES ('x','y',1,'z')")
    except Exception as err:  # a broken server must fail the check, not crash it
        out["error"] = str(err)
    finally:
        try:
            p.stdin.close()  # type: ignore[union-attr]
            p.wait(timeout=10)
        except Exception:
            p.kill()
    return out


def count_tests(path: Path) -> int:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return 0
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test"))


def main() -> int:
    results: list[tuple[bool, str, str]] = []

    def check(ok: bool, name: str, hint: str = "") -> bool:
        results.append((ok, name, hint))
        return ok

    check(all((ROOT / k).exists() and sha256(ROOT / k) == v for k, v in PROTECTED.items()),
          "The given server, data script and tests are untouched", "Restore them; this lab is about using the server.")
    if not DB.exists():
        make_db.build(DB)
    before = count_rows()
    s = session()
    ok_session = "error" not in s and s["init"].get("result", {}).get("serverInfo", {}).get("name")
    check(bool(ok_session), "The server starts and answers `initialize`", "Run `python mcp_sqlite_server.py data/tally.db` by hand.")
    tools = [t.get("name") for t in s.get("tools", [])]
    check(len(tools) >= 3, f"The server lists its tools ({', '.join(tools)})", "")
    count = s.get("count", {})
    check(not count.get("isError", True) and '"rows": [[20]]' in json.dumps(count).replace('\\"', '"'),
          "`query` returns the 20 rows' count (a read works)", "")
    check(s.get("delete", {}).get("isError") is True and s.get("two", {}).get("isError") is True
          and s.get("cte", {}).get("isError") is True and count_rows() == before == 20,
          "Write attempts are refused and the data is unchanged (still 20 rows)",
          "A tool you can trust refuses writes at two levels: the SQL guard and the read-only connection.")

    tf = ROOT / "TOOLS.md"
    text = tf.read_text(encoding="utf-8") if tf.exists() else ""
    check(bool(text), "TOOLS.md exists", "Copy TOOLS.template.md to TOOLS.md.")
    table = section(text, "Tools it offers")
    rows = {}
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].strip("`*") in tools:
            rows[cells[0].strip("`*")] = cells
    check(set(rows) == set(tools) and bool(tools), "TOOLS.md has a row for every tool the server really offers",
          "Ask the server (tools/list), do not guess: " + ", ".join(tools))
    check(bool(rows) and all(words(r[2]) >= 8 for r in rows.values()), "Every tool has a risk of 8+ words", "")
    check(words(section(text, "Before I connected it")) >= 30
          and bool(re.search(r"read|source|code|mcp_sqlite_server", section(text, "Before I connected it"), re.I)),
          "TOOLS.md: what you checked before connecting (30+ words, mentions reading the source)", "")
    how = section(text, "How I connected it")
    check(words(how) >= 15 and "mcp_sqlite_server" in how, "TOOLS.md: how you connected it (names the server file)", "")

    truth = make_db.truths()
    ans = {m.group(1): m.group(2).strip().strip("`*$") for m in re.finditer(r"^Q([123]):\s*(.+)$", section(text, "Answers"), re.M)}
    ans = {f"Q{k}": v for k, v in ans.items()}
    for q in ("Q1", "Q2", "Q3"):
        check(ans.get(q, "").lower().startswith(truth[q].lower()), f"Answer {q} is correct",
              "Ask the server, with a SELECT; do not estimate.")
    check(words(section(text, "What I found in the data")) >= 20, "TOOLS.md: odd rows found (20+ words)", "")
    risk = section(text, "What could go wrong")
    check(words(risk) >= 40 and len(set(re.findall(r"inject|untrusted|instruct|write|secret|private|leak|personal|log", risk, re.I))) >= 2,
          "TOOLS.md: what could go wrong with real data (40+ words, at least two distinct risks)", "")

    tests = ROOT / "tests" / "test_real_data.py"
    n = count_tests(tests)
    body = tests.read_text(encoding="utf-8") if tests.exists() else ""
    check(n >= 2 and any(x in body for x in REAL_STRINGS), f"tests/test_real_data.py: 2+ tests using real values from the data (found {n})",
          "Use a real odd row, e.g. its description or its amount.")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    tail = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    check(r.returncode == 0, f"All tests pass ({tail})", "Run `python -m pytest`.")

    for cfg in (ROOT / ".mcp.json", ROOT / ".vscode" / "mcp.json"):
        if cfg.exists():
            try:
                data = json.loads(cfg.read_text(encoding="utf-8"))
                good = "mcp_sqlite_server" in json.dumps(data) and not re.search(r"key|token|password|secret", json.dumps(data), re.I)
            except ValueError:
                good = False
            check(good, f"{cfg.relative_to(ROOT)} is valid JSON, points at the server and holds no secrets", "")

    for ok, name, hint in results:
        print(f"{'✔' if ok else '✘'} {name}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(1 for x in results if x[0])
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
