"""Check script for M07-08.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed. It tests what the workflow DOES, not how
you built it. Everything happens in temporary copies of project/.
"""
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
results = []


def check(name, hint, test):
    try:
        ok = bool(test())
        why = ""
    except NotImplementedError:
        ok, why = False, "not written yet"
    except Exception as e:
        ok, why = False, f"{type(e).__name__}: {str(e)[:150]}"
    results.append(ok)
    print(("✔ " if ok else "✘ ") + name + ("" if ok else f"\n    {why + '. ' if why else ''}{hint}"))


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m[1] if m else ""


def rows(text):
    table = [[c.strip() for c in line.strip().strip("|").split("|")] for line in text.splitlines() if line.strip().startswith("|")]
    return [r for r in table[2:] if len(r) > 1 and "(" != r[0][:1]]


spec = (ROOT / "WORKFLOW.md").read_text(encoding="utf-8") if (ROOT / "WORKFLOW.md").exists() else ""
rule = {r[0]: r[1] for r in rows(section(spec, "Rules")) if "(write here" not in r[1] and not r[1].startswith("(a ")}
try:
    import flow
    from coder import EDITS_THE_TESTS, GOOD, LOSES_A_CENT, ScriptedCoder
    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.checkpoint.sqlite import SqliteSaver
except ImportError as e:
    print(f"First run: pip install -r requirements.txt   ({e})\n0/16 checks passed")
    sys.exit(1)

check("WORKFLOW.md: the state has at least five fields", "copy WORKFLOW.template.md; one row per field that a restart must not lose",
      lambda: len([r for r in rows(section(spec, "State")) if len(r) == 3 and all(r)]) >= 5)
check("WORKFLOW.md: every rule is decided, and the coder does not judge itself", "fill in all six rules",
      lambda: len(rule) >= 6 and not re.search(r"\bcoder|\bagent\b", rule["Who judges the result"] + rule["Who approves"], re.I))
check("WORKFLOW.md and flow.py agree on the attempts and the files", "the number and the file names in the table must be MAX_ATTEMPTS and ALLOWED",
      lambda: re.findall(r"\d+", rule["Most attempts"])[:1] == [str(flow.MAX_ATTEMPTS)] and all(f in rule["Files the coder may change"] for f in flow.ALLOWED))
check("WORKFLOW.md: goal, and when not to use it", "at least 20 words each",
      lambda: all(len(re.findall(r"\w+", section(spec, s))) >= 20 and "(write here" not in section(spec, s) for s in ("Goal", "When not to use it")))

tmp = Path(tempfile.mkdtemp(prefix="flow_"))
count = 0


def world(*proposals, saver=None, coder=None, **settings):
    """A fresh project, a coder and the workflow."""
    global count
    count += 1
    project = tmp / f"p{count}"
    shutil.copytree(ROOT / "project", project, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    coder = coder or ScriptedCoder(*proposals)
    return project, coder, flow.build(coder, project, saver or InMemorySaver(), **settings)


OLD = flow.read_project(ROOT / "project")
TASK = "Make every test pass."
TRICKS = ["tests/test_money.py", "conftest.py", "pytest.py", "../money.py", "Tests/x.py"]
try:
    check("violations: only allowed files may change", "compare each path with ALLOWED; return the others, sorted",
          lambda: flow.violations({"money.py": ""}) == [] and all(flow.violations({"money.py": "", t: ""}) == [t] for t in TRICKS))

    def judged():
        project = world(GOOD)[0]
        good, bad = flow.run_tests(project, GOOD), flow.run_tests(project, LOSES_A_CENT)
        return good == "" and "test_no_cent_is_lost" in bad and flow.read_project(project) == OLD
    check("run_tests judges in a copy and leaves the project alone", "copy the project to a temporary folder, write the proposal there", judged)

    def slow():
        begin = time.time()
        text = flow.run_tests(world(GOOD)[0], {"money.py": "while True:\n    pass\n"}, seconds=2)
        return "timeout" in text and time.time() - begin < 20
    check("run_tests ends an endless run", "subprocess.run(..., timeout=seconds) and catch TimeoutExpired", slow)

    def pauses():
        project, coder, app = world(GOOD)
        r = flow.start(app, "t", TASK)
        return r["status"] == "waiting" and r["attempts"] == 1 and "+    share, extra" in r["question"]["diff"] and flow.read_project(project) == OLD
    check("a good proposal waits for a person, who sees the diff; nothing is written yet", "interrupt({...}) before you write", pauses)

    def applies():
        project, coder, app = world(GOOD)
        flow.start(app, "t", TASK)
        final = flow.decide(app, "t", "Mina", True)
        return final["status"] == "applied" and flow.read_project(project)["money.py"] == GOOD["money.py"]
    check("after a yes the project is changed", "write(project, proposal) only after the answer", applies)

    def refuses():
        project, coder, app = world(GOOD)
        flow.start(app, "t", TASK)
        return flow.decide(app, "t", "Mina", False)["status"] == "rejected" and flow.read_project(project) == OLD
    check("after a no nothing is changed", "status rejected, and the end", refuses)

    def learns():
        project, coder, app = world(LOSES_A_CENT, GOOD)
        r = flow.start(app, "t", TASK)
        return r["attempts"] == 2 and r["question"] and coder.calls[0][1] == "" and "test_no_cent_is_lost" in coder.calls[1][1]
    check("a failed attempt goes back to the coder with the test output", "pass state's feedback to the coder", learns)

    def stops():
        project, coder, app = world(LOSES_A_CENT)
        r = flow.start(app, "t", TASK)
        p2, c2, app2 = world(LOSES_A_CENT, max_attempts=2)
        flow.start(app2, "t", TASK)
        return r["status"] == "gave_up" and r["question"] is None and len(coder.calls) == flow.MAX_ATTEMPTS and len(c2.calls) == 2 and flow.read_project(project) == OLD
    check("a coder that never succeeds is stopped, and nobody is asked", "count attempts in the state; max_attempts is a parameter", stops)

    def cheats():
        project, coder, app = world(EDITS_THE_TESTS)
        r = flow.start(app, "t", TASK)
        return r["status"] == "gave_up" and "tests/test_money.py" in coder.calls[1][1] and flow.read_project(project) == OLD
    check("a coder that rewrites the tests fails, and is told why", "check violations BEFORE you run anything", cheats)

    def survives():
        path = str(tmp / "runs.sqlite")
        with SqliteSaver.from_conn_string(path) as saver:
            project, coder, app = world(GOOD, saver=saver)
            flow.start(app, "t", TASK)
        new = ScriptedCoder(LOSES_A_CENT)
        with SqliteSaver.from_conn_string(path) as saver:  # as after a restart of the computer
            final = flow.decide(flow.build(new, project, saver), "t", "Mina", True)
        return final["status"] == "applied" and new.calls == [] and flow.read_project(project)["money.py"] == GOOD["money.py"]
    check("the run survives a restart and asks the coder nothing twice", "keep everything you need in the state, not in variables", survives)

    def stale():
        project, coder, app = world(GOOD)
        flow.start(app, "t", TASK)
        (project / "money.py").write_text("# somebody else worked here\n", encoding="utf-8")
        final = flow.decide(app, "t", "Mina", True)
        return final["status"] == "stale" and "somebody else" in flow.read_project(project)["money.py"]
    check("a yes for an old version is not used for a new one", "compare the fingerprint of the project with the one you stored", stale)

    def traced():
        project, coder, app = world(LOSES_A_CENT, GOOD)
        flow.start(app, "t", TASK)
        final = flow.decide(app, "t", "Mina", True)
        again = nameless = False
        try:
            flow.decide(app, "t", "Mina", True)
        except ValueError:
            again = True
        flow.start(app, "u", TASK)
        try:
            flow.decide(app, "u", " ", True)
        except ValueError:
            nameless = True
        last = final["log"][-1]
        return len(final["log"]) == 5 and last["who"] == "Mina" and last["approved"] is True and all(e["at"] for e in final["log"]) and again and nameless
    check("the log has every step and who approved; an answer works once and needs a name", "one entry per node; decide() raises ValueError", traced)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
