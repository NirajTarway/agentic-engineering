# Solutions: M09-02

A reference built with the same steps. Build yours first; then compare the ideas, not the wording.

## The commit history of the reference

```text
Baseline: Tally library and the customer contract
Add SPEC.md and AGENTS.md
Add failing API tests (tests first)
Implement the API
Add CI, tasks and release notes
Fix: an empty people list is a 400   (found by check.py; the tag was moved after it)
```

Note: writing this reference, `check.py` caught a real bug in it: `?people=` (empty) was treated like a missing parameter, because `parse_qs` drops blank values. The fix is `keep_blank_values=True`, with a test. A good illustration of why the contract has a row for it.

## Reference `src/tally/api.py`
````python
"""Tally API: a small JSON-over-HTTP service on the standard library.  python -m tally.api --port 8765 [--data FILE]"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from tally.balances import balances
from tally.expenses import add_expense, load, save

ROUTES = {"/health": {"GET"}, "/expenses": {"GET", "POST"}, "/balances": {"GET"}}


class Store:
    """The expenses, in memory, optionally mirrored to a JSON file."""

    def __init__(self, path: Path | None):
        self.path = path
        self.expenses = load(path) if path else []

    def add(self, payer: str, description: str, amount_cents: int):
        self.expenses = add_expense(self.expenses, payer, description, amount_cents)
        if self.path:
            save(self.path, self.expenses)
        return self.expenses[-1]


def validate_new_expense(body) -> tuple[str, str, int]:
    """Return (payer, description, amount_cents) or raise ValueError with a message for the caller."""
    if not isinstance(body, dict):
        raise ValueError("body must be a JSON object")
    for field in ("payer", "description", "amount_cents"):
        if field not in body:
            raise ValueError(f"missing field: {field}")
    payer, description, amount = body["payer"], body["description"], body["amount_cents"]
    if not isinstance(payer, str) or not isinstance(description, str):
        raise ValueError("payer and description must be text")
    if isinstance(amount, bool) or not isinstance(amount, int):
        raise ValueError("amount_cents must be a whole number")
    return payer, description, amount


def make_handler(store: Store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep test output quiet
            pass

        def _send(self, code: int, payload) -> None:
            data = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _dispatch(self, method: str) -> None:
            url = urlparse(self.path)
            allowed = ROUTES.get(url.path)
            if allowed is None:
                return self._send(404, {"error": "not found"})
            if method not in allowed:
                return self._send(405, {"error": "method not allowed"})
            try:
                if url.path == "/health":
                    return self._send(200, {"status": "ok"})
                if url.path == "/expenses" and method == "GET":
                    return self._send(200, {"expenses": [asdict(e) for e in store.expenses]})
                if url.path == "/expenses":
                    length = int(self.headers.get("Content-Length") or 0)
                    try:
                        body = json.loads(self.rfile.read(length) or b"")
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        return self._send(400, {"error": "invalid JSON"})
                    payer, description, amount = validate_new_expense(body)
                    return self._send(201, asdict(store.add(payer, description, amount)))
                people_text = parse_qs(url.query, keep_blank_values=True).get("people", [None])[0]
                if people_text is None:
                    people = sorted({e.payer for e in store.expenses})
                else:
                    people = [p.strip() for p in people_text.split(",") if p.strip()]
                return self._send(200, {"balances": balances(store.expenses, people)})
            except ValueError as err:
                return self._send(400, {"error": str(err)})
            except Exception:  # never crash on bad input
                return self._send(500, {"error": "internal error"})

        def do_GET(self):
            self._dispatch("GET")

        def do_POST(self):
            self._dispatch("POST")

        def do_PUT(self):
            self._dispatch("PUT")

        def do_DELETE(self):
            self._dispatch("DELETE")

        def do_PATCH(self):
            self._dispatch("PATCH")

    return Handler


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="tally.api")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--data", type=Path, default=None)
    args = ap.parse_args(argv)
    server = HTTPServer(("127.0.0.1", args.port), make_handler(Store(args.data)))
    print(f"tally api listening on http://127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
````

## Reference `tests/test_api.py`
````python
import json
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

import pytest

from tally.api import Store, make_handler


@pytest.fixture
def base():
    server = HTTPServer(("127.0.0.1", 0), make_handler(Store(None)))
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


def call(url, method="GET", body=None, raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def test_health(base):
    assert call(base + "/health") == (200, {"status": "ok"})


def test_post_then_list(base):
    code, body = call(base + "/expenses", "POST", {"payer": "Asha", "description": "Pizza", "amount_cents": 2400})
    assert code == 201 and body["amount_cents"] == 2400
    assert call(base + "/expenses")[1]["expenses"][0]["payer"] == "Asha"


@pytest.mark.parametrize("body", [
    {"payer": "Asha", "description": "x"},
    {"payer": "Asha", "description": "x", "amount_cents": "5"},
    {"payer": "Asha", "description": "x", "amount_cents": 5.5},
    {"payer": "Asha", "description": "x", "amount_cents": True},
    {"payer": " ", "description": "x", "amount_cents": 5},
    {"payer": "Asha", "description": "x", "amount_cents": 0},
    {"payer": 7, "description": "x", "amount_cents": 5},
])
def test_bad_expense_is_400(base, body):
    code, out = call(base + "/expenses", "POST", body)
    assert code == 400 and "error" in out


def test_invalid_json_is_400(base):
    assert call(base + "/expenses", "POST", raw=b"{nope")[0] == 400


def test_balances(base):
    call(base + "/expenses", "POST", {"payer": "Asha", "description": "Pizza", "amount_cents": 2400})
    code, out = call(base + "/balances?people=Asha,Ben")
    assert code == 200 and out["balances"] == {"Asha": 1200, "Ben": -1200}


def test_balances_unknown_payer_is_400(base):
    call(base + "/expenses", "POST", {"payer": "Zed", "description": "x", "amount_cents": 100})
    assert call(base + "/balances?people=Asha")[0] == 400


def test_404_and_405(base):
    assert call(base + "/nope") == (404, {"error": "not found"})
    assert call(base + "/expenses", "DELETE") == (405, {"error": "method not allowed"})


def test_empty_people_is_400(base):
    assert call(base + "/balances?people=")[0] == 400
````

## Reference `SPEC.md`
````markdown
# Spec: Tally API

## Goal

Let other programs record expenses and ask who owes whom over HTTP, using the Tally library, so that a phone app or a script does not need to run the command line. The callers are small clients that send and receive JSON.

## Scope

- `GET /health` returns 200 and `{"status": "ok"}`.
- `GET /expenses` returns 200 and the expenses in the order they were added.
- `POST /expenses` validates `payer`, `description` and `amount_cents` and returns 201 with the new expense, or 400 with an error message.
- `GET /balances?people=...` returns 200 and the library's balances, using everyone who has paid (sorted) when `people` is left out; 400 for an unknown payer or an empty list.
- Any other path is 404 and a wrong method on a known path is 405; all responses are JSON.

## Decisions

The server uses `http.server` from the standard library, so there is nothing to install. State lives in a `Store` object that wraps the library's `load` and `save`; with `--data` it saves after every successful change and reads the file at start. Validation happens in one function that raises `ValueError` with a message, and the handler turns every `ValueError` into a 400, so the library's own checks (blank payer, non-positive amount) are reused. A broad guard returns 500 for anything unexpected so the server never dies on bad input.

## Non-goals

No authentication or HTTPS, since it is meant to run locally for now. No deleting or editing expenses. No pagination, no concurrency guarantees beyond one process, and no web page.

## Acceptance

1. `GET /health` answers 200 with `{"status": "ok"}`.
2. A valid `POST /expenses` answers 201 and the expense shows up in `GET /expenses` in order.
3. Each kind of bad body (missing field, wrong type, float, boolean, blank payer, zero, negative, invalid JSON) answers 400 with an `error` message.
4. `GET /balances?people=Asha,Ben` returns balances that add up to zero, and an unknown payer gives 400.
5. Unknown paths give 404 and `DELETE /expenses` gives 405, both as JSON.
6. With `--data FILE` a restart of the server shows the same expenses.
7. The server keeps answering after all of the above.
````

## Reference `TASKS.md`
````markdown
# Tasks

- [x] Write the failing API tests for every row of the contract (tests first).
- [x] Implement the store and `GET /health`, `GET /expenses`, `POST /expenses` with validation.
- [x] Implement `GET /balances`, the 404 and 405 answers and the `--data` persistence.
- [x] Add the CI workflow, run the full check, write the release notes and tag v0.1.0.
````

## Reference `AGENTS.md`
````markdown
# Instructions for agents working in this repository

## Commands

Install: `pip install -r requirements.txt`. Test: `python -m pytest -q`. Run the server: `python -m tally.api --port 8765 --data tally-api.json`. Check everything: `python check.py`.

## Conventions

Standard library only for the service. Money is whole cents (ints), never floats. Write the test first and watch it fail before the code. Keep functions small and return JSON for every response, including errors. One task per commit with a message that says what and why.

## Boundaries

Do not edit CONTRACT.md or the existing library tests. Do not add dependencies. Do not change the behaviour of the library in `src/tally` outside `api.py`. Do not commit data files or keys. Ask before deleting anything.
````

## Reference `.github/workflows/ci.yml`
(The action versions are those that were current when this was written; **look up the current ones**. Earlier in this course's research, newer major versions were seen.)
````yaml
name: ci
on:
  push:
    branches: [main]
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python -m pytest -q
````

## Reference `RELEASE_NOTES.md`
````markdown
# Release notes: v0.1.0

First release of the Tally API.

- `GET /health`, `GET /expenses`, `POST /expenses` and `GET /balances` as described in CONTRACT.md.
- Validation with clear 400 errors, JSON 404 and 405 answers, and no crashes on bad input.
- Optional persistence with `--data FILE`.

Not included: authentication, editing or deleting expenses. Run it with `python -m tally.api --port 8765`.
````

## Exercise 1
Example: "400 for a boolean amount" -> SPEC Acceptance 3 -> `test_bad_expense_is_400[body3]` -> task 1 (tests) -> the "Add failing API tests" commit and the "Implement the API" commit. The weakest chain is usually the decisions the contract leaves open (the data file format at start-up): they appear in SPEC "Decisions" but in no test until you write one.

## Exercise 2
Typical finds: a very large amount works (Python ints do not overflow) but may be nonsense for the business; a body that is not UTF-8 may raise `UnicodeDecodeError` (the reference handles it as invalid JSON); two simultaneous POSTs are safe with one thread in `HTTPServer` but would not be with a threading server unless the store is locked. Each is a test first, then a fix.

## Exercise 3
Look for: boolean-as-int accepted, error paths that return HTML, a handler that can crash, secrets or data files committed, tests that only check status codes, a spec that restates the code instead of the intent, a CI workflow with write permissions.

## Exercise 4
Spec first made you decide the index meaning, the 404 for a missing index, and the data-file behaviour *before* writing code; the tests then pinned them, and the release notes could say exactly what changed.

## Exercise 5
Typical gaps: how to run the server with a data file, where validation lives, how errors become 400s, why the library is not touched, what the check script tests.

## Self-check
1. A test written first fails for the right reason and defines done; written after, it tends to describe what the code does.
2. AGENTS.md: commands, conventions and boundaries for the agent. SPEC.md: what to build and how you will know it is right.
3. A compromised or confused workflow can only do what its token may do.
4. So the tag identifies exactly what shipped and what it contained.
5. You own the spec, the tasks, AGENTS.md, the review, the CI policy and the release decision; the agent can draft tests, code and notes under your review.
