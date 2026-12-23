"""A tiny, READ-ONLY MCP server for a SQLite file. Standard library only.

    python mcp_sqlite_server.py data/tally.db

Speaks JSON-RPC 2.0 over stdin/stdout, one message per line (the MCP stdio transport). It offers three
tools: list_tables, describe_table and query (SELECT only, at most 50 rows). The database is opened
read-only, so even a clever query cannot change it. Logs go to stderr, never stdout.
This is a teaching server, small enough to read in five minutes. Read it before you connect it.
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
from pathlib import Path

MAX_ROWS = 50
DEFAULT_VERSION = "2025-11-25"

TOOLS = [
    {"name": "list_tables", "description": "List the tables in the database.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "describe_table", "description": "Show the columns of one table.",
     "inputSchema": {"type": "object", "properties": {"table": {"type": "string"}}, "required": ["table"]}},
    {"name": "query", "description": f"Run ONE read-only SELECT statement (at most {MAX_ROWS} rows are returned).",
     "inputSchema": {"type": "object", "properties": {"sql": {"type": "string"}}, "required": ["sql"]}},
]


def connect(path: str) -> sqlite3.Connection:
    uri = Path(path).resolve().as_uri() + "?mode=ro"
    con = sqlite3.connect(uri, uri=True)
    con.execute("PRAGMA query_only = ON")
    return con


def run_query(con: sqlite3.Connection, sql: str) -> str:
    stmt = sql.strip().rstrip(";").strip()
    if ";" in stmt or not re.match(r"(?is)^(select|with)\b", stmt):
        raise ValueError("only a single SELECT statement is allowed")
    cur = con.execute(stmt)
    cols = [d[0] for d in cur.description or []]
    rows = cur.fetchmany(MAX_ROWS + 1)
    return json.dumps({"columns": cols, "rows": rows[:MAX_ROWS], "truncated": len(rows) > MAX_ROWS})


def call_tool(con: sqlite3.Connection, name: str, args: dict) -> str:
    if name == "list_tables":
        return json.dumps([r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")])
    if name == "describe_table":
        table = str(args.get("table", ""))
        if not re.fullmatch(r"\w+", table):
            raise ValueError("bad table name")
        return json.dumps([{"name": r[1], "type": r[2]} for r in con.execute(f"PRAGMA table_info({table})")])
    if name == "query":
        return run_query(con, str(args.get("sql", "")))
    raise KeyError(name)


def handle(con: sqlite3.Connection, msg: dict) -> dict | None:
    mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if mid is None:
        return None  # a notification: no reply
    if method == "initialize":
        result = {"protocolVersion": params.get("protocolVersion", DEFAULT_VERSION), "capabilities": {"tools": {}},
                  "serverInfo": {"name": "tally-sqlite-readonly", "version": "0.1.0"}}
    elif method == "tools/list":
        result = {"resultType": "complete", "tools": TOOLS}
    elif method == "tools/call":
        try:
            text, is_error = call_tool(con, params.get("name", ""), params.get("arguments") or {}), False
        except KeyError:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": f"Unknown tool: {params.get('name')}"}}
        except (ValueError, sqlite3.Error) as err:
            text, is_error = f"error: {err}", True
        result = {"resultType": "complete", "content": [{"type": "text", "text": text}], "isError": is_error}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python mcp_sqlite_server.py <database file>", file=sys.stderr)
        return 2
    con = connect(sys.argv[1])
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            reply = handle(con, json.loads(line))
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
