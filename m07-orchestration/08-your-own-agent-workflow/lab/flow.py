"""An agent workflow as a program: the coder proposes, the tests judge, a person approves."""
import difflib
import hashlib
import operator
import pathlib
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

MAX_ATTEMPTS = 3
ALLOWED = ("money.py",)  # the only files the coder may change
TEST_SECONDS = 60


class State(TypedDict, total=False):
    task: str
    attempt: int
    proposal: dict  # {"path": "new text"}
    base: str  # fingerprint of the project that the proposal was made for
    feedback: str  # "" means: the tests passed
    status: str  # "waiting", "applied", "rejected", "gave_up" or "stale"
    log: Annotated[list, operator.add]  # new entries are added, never replaced


def read_project(project):
    """The project's files as {"path/with/slashes": "text"}. Given."""
    root = pathlib.Path(project)
    return {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in sorted(root.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts}


def fingerprint(files):
    """A short name for exactly this content. Given."""
    return hashlib.sha256(repr(sorted(files.items())).encode("utf-8")).hexdigest()[:12]


def diff(before, proposal):
    """What a person has to read before saying yes. Given."""
    out = []
    for path, text in proposal.items():
        out += difflib.unified_diff(before.get(path, "").splitlines(), text.splitlines(), "now/" + path, "proposed/" + path, lineterm="")
    return "\n".join(out)


def violations(proposal, allowed=ALLOWED):
    """The paths of the proposal that are not in the list of allowed files, sorted.

    A list of what is ALLOWED, not of what is forbidden: nobody can list every trick (the tests,
    a new conftest.py, a file named pytest.py, "../", another spelling of the same path ...).
    """
    raise NotImplementedError


def run_tests(project, proposal, seconds=TEST_SECONDS):
    """Judge a proposal: return "" if the tests pass, else the end of their output.

    Work in a temporary COPY of the project: write the proposal there and run
    `python -m pytest -q` in it, with a time limit. A run that takes too long is a failure
    with the word "timeout" in the text. The project itself is not touched.
    """
    raise NotImplementedError


def write(folder, proposal):
    """Write the proposed files into a folder. Given."""
    for path, text in proposal.items():
        target = pathlib.Path(folder) / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")


def entry(event, **facts):
    """One line of the log: what happened, when, and the facts. Given."""
    return {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "event": event, **facts}


def build(coder, project, checkpointer, max_attempts=MAX_ATTEMPTS):
    """The compiled graph: code -> judge -> (code again | approve | the end) -> (apply | the end).

    code     counts the attempt and asks the coder; gives it the feedback of the last attempt
    judge    first `violations`: a forbidden path is a failed attempt, and nothing is run.
             Then `run_tests`. Never believe a word of the coder about its own work.
    after    passed: approve. Failed: code again, but at most `max_attempts` attempts, then
             the end with status "gave_up".
    approve  pauses with interrupt({"diff": ..., "tests": "passed", "attempts": ...}). It is
             resumed with {"who": name, "approved": True or False}.
             No: status "rejected". Yes, but the project changed since the proposal was made:
             status "stale", and nothing is written. Yes: `write` to the project, "applied".
    Every node adds one `entry` to the log; the one of `approve` has who= and approved=.
    """
    raise NotImplementedError


def start(app, thread, task):
    """Run until the pause or the end. Return {"status", "attempts", "question"}: `question` is
    what the pause shows, or None if nobody is asked."""
    raise NotImplementedError


def decide(app, thread, who, approved):
    """Continue a waiting run with a person's answer. Return the final state.

    Raise ValueError if `who` is empty, or if this run is not waiting for anybody: an answer
    must never be used twice.
    """
    raise NotImplementedError
