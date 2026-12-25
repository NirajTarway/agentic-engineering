# Lab: the library that is too old

Tally formats amounts with a small library, `tallyfmt`. Tally needs `tallyfmt` **version 2** (it calls `tallyfmt.money()`, new in 2.0). The folder `packages/` holds a version 1 and a version 2 of it, so everything works offline-style and no real package name is involved. You will create an environment, hit the failure, fix it *properly* (declare, install, lock), and prove it from a fresh copy.

**Windows vs macOS/Linux:** the environment's Python is `.venv\Scripts\python` on Windows and `.venv/bin/python` elsewhere. Commands below use `.venv/bin/python`; swap if you are on Windows.

## Setup

Copy this `lab/` folder somewhere outside the course repository. Check you have uv: `uv --version` (install notes in the lesson; if you cannot install uv, use the fallback column in the lesson's table, and the check script accepts either).

## Steps

1. **You:** look at the project before touching anything: `pyproject.toml` (what does it say about dependencies? nothing), `src/tally/format.py` (it imports `tallyfmt`), `packages/` (two versions).
2. **You:** create the environment: `uv venv`. Open the new `.venv` folder and find `pyvenv.cfg`, the `python` program and `site-packages`. **What you should see:** a folder with those three things.
3. **You (simulating an old setup):** install the *old* library and the project into it: `uv pip install ./packages/tallyfmt-1.0 -e . pytest`
4. **You:** run `.venv/bin/python -m tally 1250`. **What you should see:** `AttributeError: module 'tallyfmt' has no attribute 'money'`. This is the failure: the environment has version 1.
5. **Agent (optional):** ask: "tally fails with this error [paste it]. The project has two tallyfmt versions in `packages/`. Give me the commands to fix it properly: declared in pyproject.toml, locked, and no global installs. Do not run anything." **You:** read the commands. Are they installing into `.venv`? Do they edit `pyproject.toml`? Do they pip-install a name from the internet instead of the local folder? Run only what you understand.
6. **You:** the fix with uv: `uv add ./packages/tallyfmt-2.0`. **What you should see:** `- tallyfmt==1.0.0` and `+ tallyfmt==2.0.0`, then `pyproject.toml` listing `tallyfmt` and a new `uv.lock`. (Without uv: edit `pyproject.toml` so `dependencies = ["tallyfmt>=2"]`, write `./packages/tallyfmt-2.0`, `-e .` and `pytest>=8` as lines in `requirements.txt`, and `pip install -r requirements.txt` into `.venv`.)
7. **You:** `.venv/bin/python -m tally 1250` prints `$12.50`, and `uv run pytest -q` ends with `1 passed`.
8. **You: the fresh-clone test.** Copy the project to a **new empty folder without `.venv`** (copy `pyproject.toml`, `uv.lock`, `requirements.txt`, `.gitignore`, `src/`, `tests/`, `packages/`). There run `uv sync`, then `uv run pytest -q`. **What you should see:** it works. If it does not, something you installed is not declared: find it.
9. **You:** copy `ENV_NOTES.template.md` to `ENV_NOTES.md` and fill the three sections.
10. **You:** from the lab folder run `python check.py`.

**What you should see:** `14/14 checks passed`. Before you start, the same command shows `3/14`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| a virtual environment exists | you ran `uv venv` in another folder, or named it something else; the lab expects `.venv` here |
| tallyfmt 2 or newer is installed | you still have version 1: run step 6 |
| python -m tally prints `$12.50` | the project is not installed in the environment: `uv sync` (or `pip install -e .`) |
| the global Python was not polluted | you ran `pip install` without the venv. Uninstall from the global Python and redo it inside `.venv` |
| pyproject.toml declares tallyfmt | you installed but did not declare. `uv add` does both; `uv pip install` only installs |
| exact versions recorded | run `uv lock`, or put the `./packages/tallyfmt-2.0` line in `requirements.txt` |
