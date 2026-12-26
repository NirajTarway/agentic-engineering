# M07-08 Your own agent workflow in LangGraph

| | |
|---|---|
| **Objectives** | turn the leader/worker, stop-rule and approval patterns of this module into a program; keep the state of a run so that it survives a restart and waits for a person; know when a script or your editor's own agent is the better choice |
| **Prerequisites** | [M06-04](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M06-06](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M07-02](../02-sub-agents-and-leader-worker/README.md), [M07-07](../07-human-approval-checkpoints/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, LangGraph 1.3.6 (installed by the lab). No key and no account: the coder is a scripted stand-in |

## Why it matters

So far you steered agents by hand, or with your editor's own features. Some jobs come back every day: repair the failing nightly test, update a dependency, translate a new text. Then you want the steps to be the same every time, whoever starts them, and you want the rules (how many attempts, which files, who says yes) to hold even if the agent disagrees. Rules in a prompt are requests. Rules in a program are rules.

## Intuition

Think of a workshop with a job card. The card travels with the job: what is wanted, what was tried, what the inspector said, who signed. If the workshop closes for the night, nobody has to remember anything: the card is on the desk in the morning. The worker is free in *how* to do the job. The card decides *what happens next*.

### The picture

The coder proposes, the tests judge, a person approves.

```mermaid
flowchart TD
  S(["Task"]) --> C["code<br/>the coder proposes"]
  C --> J{"judge<br/>allowed files? tests pass?"}
  J -->|"no, attempts left"| C
  J -->|"no, 3 attempts used"| G(["gave_up"])
  J -->|yes| P["approve<br/>pause: a person reads the diff"]
  P -->|no| R(["rejected"])
  P -->|"yes, but the project changed"| T(["stale"])
  P -->|yes| A(["applied"])
```

## Concepts

**A graph with a state.** *LangGraph* is a Python library for such workflows. You write **nodes** (functions that read the state and return changes to it) and **edges** (what comes next). The **state** is the job card.

**A checkpointer** saves the state after every step, here in a small SQLite file. A run has a name, the `thread_id`. With the same name you continue it, in another process or on another day.

**`interrupt()`** pauses the run and hands a question to a person. The answer comes later with `Command(resume=...)`. One trap: when the run continues, the node starts again **from its first line**. So nothing that changes the world may stand above the `interrupt`.

**The judge is not the worker.** The coder may say "all tests pass". The program runs them itself, in a copy, with a time limit.

**Allowed, not forbidden.** You could forbid the coder to touch `tests/`. Then it adds a `conftest.py` that skips every test, or a file named `pytest.py` that is started instead of the real one. A list of what is *allowed* is one line and has no such holes.

**A yes belongs to one version.** The person approved *this* diff for *that* project. If a colleague changed the project in the meantime, the yes is void. A fingerprint of the files tells you.

## Walkthrough (an example)

Mina's project splits amounts between people. `split_cents(1000, 3)` gives 999 cents: one is lost. She starts a run.

1. **code:** the coder proposes a version that checks for zero people, and still loses the cent.
2. **judge:** `money.py` is allowed. The tests run in a copy: `test_no_cent_is_lost` fails. Attempt 1 of 3.
3. **code:** the coder gets the test's output and proposes `divmod`. **judge:** everything passes.
4. **approve:** the run pauses. Mina sees the diff, "tests: passed" and "attempts: 2". She goes to lunch and her computer restarts.
5. After lunch she says yes. The run is loaded from the file. The coder is **not** asked again. The project is unchanged since the proposal, so the change is written, and the log's fifth line has her name.

If the coder had rewritten the tests instead, it would have failed at step 2 without anything being run.

## In your tool

**You may not need this.** Checked on 2026-12-26: agentic editors already have the loop, the diff and the question for one job at your desk (M06-04, M07-06). Build your own workflow when the *same* job comes back, when it must wait for someone who is not at the keyboard, or when a rule must hold for every tool.

| Situation | Take |
|---|---|
| one repair, you are there | your editor's agent |
| fixed steps, nobody is asked | a plain script, or CI (M07-06) |
| waits, loops, survives restarts, several people | a workflow like this one |
| the worker should be a full coding agent | the same graph; the `code` node starts an agent's command line or SDK, in a sandbox |

The coder here is a function: `coder(task, files, feedback)` returns the new text of the files. `live.py` puts a real model in its place.

We ran it with two small open models in Ollama (2026-12-26, once each). `qwen2.5-coder:1.5b` failed three times, and the workflow gave up as it should. `qwen3:1.7b` repaired the function at the first attempt: the check was green and the change was approved. Now look at the diff it proposed:

```diff
-"""Tally: split an amount between people, in whole cents."""
-
-
 def split_cents(total, people):
-    """Return one share per person. The shares must add up to `total`."""
-    return [total // people] * people
+    if people == 0:
+        raise ValueError("0 people must be a ValueError")
+    per_person = total // people
+    remainder = total % people
+    return [per_person + 1 if i < remainder else per_person for i in range(people)]
```

The arithmetic is right. **Both docstrings are gone**, and no test noticed. This is what the approval step is for: the check answers "does it work?", and only a reader sees "what else did it change?".


**More about the library:** the course AI Engineering has a whole module on [LangChain, LangGraph, MCP and tracing](https://github.com/NirajTarway/ai-engineering/tree/main/e10-frameworks-and-tools), with [LangGraph in depth](https://github.com/NirajTarway/ai-engineering/tree/main/e10-frameworks-and-tools/04-workflows-with-langgraph) and [framework or plain code?](https://github.com/NirajTarway/ai-engineering/tree/main/e10-frameworks-and-tools/09-framework-or-plain-code).

## Common mistakes

1. **Believing the worker's report** instead of running the check.
2. **No limit on attempts**, or a limit that only stands in the prompt.
3. **Listing what is forbidden** instead of what is allowed.
4. **Acting before the pause**: it happens again when the run continues.
5. **Keeping facts in variables**: they are gone after a restart.
6. **Thinking that a copy is a sandbox.** The proposed code still runs with *your* rights: it could read your files or use the network. For anything but a scripted coder, use a container or a user without rights (M06-04).

## Summary and key takeaways

- Write a workflow when the same job returns and its rules must hold.
- The state is the job card: everything a restart must not lose.
- The coder proposes, the tests judge, a person approves, and each of them is somebody else.
- Allow-lists, limits and time-outs belong in the program, not in the prompt.
- An approval is for one version, is used once, and is logged with a name.

## Further reading

Checked on 2026-12-26 (links opened and returned a page).

- LangGraph documentation: [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) and [persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- Anthropic: [Building effective agents](https://www.anthropic.com/research/building-effective-agents), on when a workflow is better than an agent

## Navigation

Previous: [M07-07 Human approval checkpoints](../07-human-approval-checkpoints/README.md) · Module: [M07](../README.md) · Next: [M08-01 Security](../../m08-risk/01-security-and-prompt-injection/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
