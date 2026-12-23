# Lab: give the agent a database, read-only

You will connect a small, **read-only** MCP server to your editor, use it to answer three questions about Tally's sample data, find odd rows, and write tests from real values. Before connecting anything you will read what it can do.

> **Honest note on testing.** The server and `check.py` were tested with a scripted client that speaks the MCP stdio protocol. They were **not** tested against every editor, and MCP is still changing: the specification now has a newer version that drops the opening handshake, while this server answers both styles. If your editor cannot connect, the fallback in step 3 still lets you finish the lab.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python make_db.py
pytest
python check.py
```

**What you should see:** `make_db.py` prints `created data/tally.db with 20 expenses`, `pytest` shows `19 passed`, and `check.py` ends with `6/17 checks passed` (the server works; your notes and tests are still missing).

> **Risk note.** An MCP server is a program your editor starts on your machine, and what it returns goes into the agent's context. This one is read-only and tiny; a real one may not be. **Read the source before you connect any server** (step 2), and prefer read-only access.

## Steps

1. **You:** read `QUESTIONS.md`.
2. **You:** **read `mcp_sqlite_server.py`** (about 100 lines). Find: how the database is opened, what the `query` tool allows, what it logs and where, whether it touches the network or runs commands. You will write down what you found.
3. **You:** connect it to your editor. The command the editor must run is `python /full/path/to/mcp_sqlite_server.py /full/path/to/data/tally.db` (use **absolute paths** and the Python from your virtual environment). How to register it differs by tool; see "In your tool" in the lesson. If your tool cannot use MCP servers, you can still do the lab: run the server by hand and send it the JSON-RPC lines yourself (the lesson shows how), or ask your agent to run `sqlite3`-style queries with a small script, noting that this is not MCP.
4. **You (and Agent):** ask the agent the three questions, and require it to **show the query** it ran. Check the answers make sense.
5. **You:** ask the agent to find unusual rows (smallest amounts, odd characters, punctuation). Pick two.
6. **Agent:** write `tests/test_real_data.py` with at least two tests that use real values from those rows. Review them.
7. **You:** copy `TOOLS.template.md` to `TOOLS.md` and fill it in: the tools the server really offers (ask it with `tools/list`, or look at the code) with a risk for each, what you checked before connecting, how you connected, your three answers, the odd rows, and what could go wrong on a real database.
8. **You:** `python check.py`.
   *What you should see:* every line ✔, `17/17 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ The given server, data script and tests are untouched | you edited `mcp_sqlite_server.py`, `make_db.py` or a given test |
| ✘ TOOLS.md has a row for every tool | list exactly the tools the server offers (`list_tables`, `describe_table`, `query`) |
| ✘ Every tool has a risk of 8+ words | say what data it reaches and what could go wrong |
| ✘ Answer Qn is correct | ask the server with a `SELECT`; do not estimate |
| ✘ ... could go wrong ... | 40+ words naming at least two different risks (for example leaks, injection, writes) |
| ✘ tests/test_real_data.py | two or more tests that use a real string or number from the data |
| ✘ .mcp.json / .vscode/mcp.json ... | if you made one, it must be valid JSON, point at the server, and hold no secrets |

`check.py` starts the server itself, tries a read, and then tries three write attempts to confirm that the data cannot be changed.
