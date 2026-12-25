# Solutions: M07-04

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `TOOLS.md`

````markdown
## Tools it offers
| Tool | What it can do | Risk (at least 8 words: data it can reach, what could go wrong) |
|---|---|---|
| list_tables | lists the table names | low: it only shows table names, but names can hint at what sensitive data exists in a real database |
| describe_table | shows the columns of a table | low: reveals the schema, which helps an attacker or a confused agent write better queries |
| query | runs one read-only SELECT, at most 50 rows | medium: it can read every row in the file, so a real database could leak personal data into the agent's context |

## Before I connected it
I read mcp_sqlite_server.py from top to bottom: it is about 100 lines. I looked for anything that writes, runs shell commands or touches the network, and checked how the database is opened. It opens read-only with query_only on, allows one SELECT or WITH statement, caps rows at 50 and logs only to stderr. That was enough for sample data.

## How I connected it
I added it to my editor as a local stdio server, running the command: python /full/path/to/mcp_sqlite_server.py /full/path/to/data/tally.db, using absolute paths because the editor starts it from another folder.

## Answers
Q1: 874.98
Q2: Asha
Q3: 4

## What I found in the data
One expense has an amount of only 5 cents with a description containing an accented letter, Café stop, which tests the leading zero in the formatting and non-ASCII text. Another description, Groceries, weekly, contains a comma, which would break a naive CSV export.

## What could go wrong
With a real database the query tool could read personal or financial data into the agent's context, from where it might be sent to a model provider or echoed into a file. Text stored in rows, such as descriptions or comments, is untrusted and could contain instructions aimed at the agent, which is prompt injection. I would give the server a read-only account on a copy, limit the tables it can see, and keep a log of every query it runs.
````

## Lab: `tests/test_real_data.py`

```python
from tally.cli import cents_to_dollars, main


def test_small_amounts_format_with_leading_zero():
    assert cents_to_dollars(5) == "0.05"


def test_description_with_accent_and_comma_round_trips(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    assert main(["--file", f, "add", "Ben", "Café stop", "0.05"]) == 0
    assert main(["--file", f, "add", "Ben", "Groceries, weekly", "81.23"]) == 0
    capsys.readouterr()
    assert main(["--file", f, "list"]) == 0
    out = capsys.readouterr().out
    assert "Café stop" in out and "Groceries, weekly" in out and "81.23" in out
```

The answers come from `data/tally.db`: total 874.98, Asha paid the most, 4 taxi expenses. With these files `python check.py` shows `17/17 checks passed`.

## Exercise 1
```
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25"}}
{"jsonrpc":"2.0","id":2,"method":"tools/list"}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_tables","arguments":{}}}
```
Start with `python mcp_sqlite_server.py data/tally.db` and type or pipe the lines. The replies are one JSON line each; the third contains `["expenses"]` inside a text content item.

## Exercise 2
Logs, if any, go to standard error. Standard output is the channel for protocol messages: anything else there would be parsed by the client as a message and could break the session.

## Exercise 3
Typical: `DELETE ...` (stopped by the "only SELECT or WITH" guard), `SELECT 1; DROP TABLE expenses` (stopped by the single-statement rule), `WITH t AS (SELECT 1) INSERT ...` (passes the text guard but is stopped by `query_only` and the read-only connection), `PRAGMA writable_schema=1` (not a SELECT), or a comment trick such as `/* */ DELETE` (not a SELECT at the start). The lesson: two independent layers, text guard and database mode.

## Exercise 4
The new tool needs an entry in `TOOLS` and a branch in `call_tool`; it must stay read-only, and the risk row says what it reveals.

## Exercise 5
Run it only against a copy; every call needs explicit approval with the statement shown; log every call; no network. Or do not offer the tool at all.

## Self-check
1. Extra tools: the ability to read or act on something outside the editor, through a standard protocol.
2. Reading cannot destroy anything; writing can, and errors in writing are harder to undo.
3. A tool result can contain text written by someone else (rows, pages, issues), including text aimed at the agent.
4. It runs on your machine with your permissions, and what it returns enters the agent's context.
5. The editor may start the server from a different working directory, so relative paths break.
