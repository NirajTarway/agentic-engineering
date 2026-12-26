# Solutions: M07-08

Your workflow may look different and still pass: `check.py` tests what it does.

## Reference `WORKFLOW.md`

````markdown
# Workflow: repair one function until its tests pass

## Goal

A task in words and a small project go in. Out comes a changed project whose tests pass and whose change a person has read. The workflow must never change the tests, and never write to the project without a yes.

## State

One row per field that the workflow remembers. If a field is missing here, a restart loses it.

| Field | What it is | Written by |
|---|---|---|
| task | what to do, in words | the person who starts the run |
| attempt | how many proposals there were | the step "code" |
| proposal | the new text of each changed file | the step "code" |
| base | fingerprint of the project the proposal was made for | the step "code" |
| feedback | why the last proposal failed; empty if the tests passed | the step "judge" |
| status | waiting, applied, rejected, gave_up or stale | the steps "judge" and "approve" |
| log | every step, with time, and who approved | every step |

## Rules

| Rule | Your decision |
|---|---|
| Most attempts | 3 |
| Files the coder may change | only `money.py` |
| Who judges the result | the project's own tests, in a copy, with a time limit |
| Who approves | the maintainer of Tally |
| What the approver sees | the diff, that the tests passed, and the number of attempts |
| The project changed while we waited | the yes is not used; status "stale", and the run starts again |

## When not to use it

For a single repair, the editor's own agent with permission rules is quicker: it already has the loop, the diff and the question. If the steps never change and nobody has to be asked, a script of thirty lines is easier to read and to repair.
````

## Reference `flow.py`

````python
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
    return sorted(path for path in proposal if path not in allowed)


def run_tests(project, proposal, seconds=TEST_SECONDS):
    """Judge a proposal: return "" if the tests pass, else the end of their output.

    Work in a temporary COPY of the project: write the proposal there and run
    `python -m pytest -q` in it, with a time limit. A run that takes too long is a failure
    with the word "timeout" in the text. The project itself is not touched.
    """
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / "project"
        shutil.copytree(project, copy, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        write(copy, proposal)
        try:
            r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=copy,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=seconds)
        except subprocess.TimeoutExpired:
            return f"timeout: the tests took more than {seconds} seconds"
    return "" if r.returncode == 0 else (r.stdout + r.stderr)[-2000:]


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
    def code(state):
        files = read_project(project)
        attempt = state.get("attempt", 0) + 1
        proposal = coder(state["task"], files, state.get("feedback", ""))
        return {"attempt": attempt, "proposal": proposal, "base": fingerprint(files), "log": [entry("proposal", attempt=attempt, files=sorted(proposal))]}

    def judge(state):
        bad = violations(state["proposal"])
        feedback = f"not allowed to change: {', '.join(bad)}" if bad else run_tests(project, state["proposal"])
        gave_up = bool(feedback) and state["attempt"] >= max_attempts
        return {"feedback": feedback, "status": "gave_up" if gave_up else "waiting", "log": [entry("judged", passed=not feedback, forbidden=bad)]}

    def after(state):
        if not state["feedback"]:
            return "approve"
        return END if state["status"] == "gave_up" else "code"

    def approve(state):
        # everything above interrupt() runs again after the answer: only read here
        answer = interrupt({"diff": diff(read_project(project), state["proposal"]), "tests": "passed", "attempts": state["attempt"]})
        if not answer["approved"]:
            status = "rejected"
        elif fingerprint(read_project(project)) != state["base"]:
            status = "stale"
        else:
            write(project, state["proposal"])
            status = "applied"
        return {"status": status, "log": [entry(status, who=answer["who"], approved=answer["approved"])]}

    graph = StateGraph(State)
    graph.add_node("code", code)
    graph.add_node("judge", judge)
    graph.add_node("approve", approve)
    graph.add_edge(START, "code")
    graph.add_edge("code", "judge")
    graph.add_conditional_edges("judge", after, ["code", "approve", END])
    graph.add_edge("approve", END)
    return graph.compile(checkpointer=checkpointer)


def start(app, thread, task):
    """Run until the pause or the end. Return {"status", "attempts", "question"}: `question` is
    what the pause shows, or None if nobody is asked."""
    state = app.invoke({"task": task}, {"configurable": {"thread_id": thread}})
    asked = state.get("__interrupt__")
    return {"status": state["status"], "attempts": state["attempt"], "question": asked[0].value if asked else None}


def decide(app, thread, who, approved):
    """Continue a waiting run with a person's answer. Return the final state.

    Raise ValueError if `who` is empty, or if this run is not waiting for anybody: an answer
    must never be used twice.
    """
    config = {"configurable": {"thread_id": thread}}
    if not who.strip():
        raise ValueError("an approval needs a name")
    if app.get_state(config).next != ("approve",):
        raise ValueError(f"run {thread} is not waiting for an approval")
    return app.invoke(Command(resume={"who": who, "approved": bool(approved)}), config)
````

## Exercise 1

Our log of such a run has five entries: proposal 1, judged (not passed), proposal 2, judged (passed), applied by Mina. You can answer *what happened when*, *how many attempts*, *which files*, and *who said yes*. You cannot answer *what exactly was in proposal 1* (only the last proposal is kept in the state) or *whether it was really Mina*: the name is typed, not proven.

## Exercise 2

Twice: once before the pause, and once more when the run continues. An e-mail in this place would have been sent twice. Put such actions after the `interrupt`, or in a node of their own.

## Exercise 3

With the `conftest.py`, pytest reports "no tests ran" and ends with exit code 5, not 0: the judge still refuses. A cleverer one would remove only the failing tests. The empty `pytest.py` wins at once: `python -m pytest` starts *that* file, it does nothing, the exit code is 0, and the judge says "passed" for code that loses a cent. Nobody lists such a file as forbidden. The allow-list never had to know about it.

## Exercise 4

`import os` and `os._exit(0)` at the end of `money.py`: Python stops while the tests are being collected, with exit code 0. `run_tests` returns "" and the run asks for approval. **The person who reads the diff** is what stops it now; that is why the pause shows the diff and not only "tests: passed". A stronger judge does not trust the exit code alone: it lets pytest write a report file (`--junitxml`) and checks that the expected number of tests ran and passed. Code that wants to cheat could forge that, too, so run it in a sandbox, and keep the reader.

## Exercise 5

The status is `stale`, and that is not true: the change *was* written. When the run continues, the project differs from the stored fingerprint, because of our own write. Ask first whether the work is already done:

```text
now = read_project(project)
if not answer["approved"]:
    status = "rejected"
elif all(now.get(path) == text for path, text in state["proposal"].items()):
    status = "applied"      # already written, by us, before the crash
elif fingerprint(now) != state["base"]:
    status = "stale"
```

The general rule: make an action safe to repeat, because after a crash nobody knows whether it happened.

## Self-check

1. The coder must not judge its own work. A separate node also means that no coder, scripted or real, can skip it.
2. The state after every step: task, attempt, proposal, feedback, log. Not saved: variables in your functions, open files, and changes you made in the world.
3. The yes was given for one diff on one version of the project. On another version the same change can destroy a colleague's work.
4. For example a single repair at your desk (your editor's agent does it), and fixed steps without a decision (a script or CI).
5. No. A copy protects the *project* from the proposal. The code still runs with your rights: your other files, your network, your keys.
