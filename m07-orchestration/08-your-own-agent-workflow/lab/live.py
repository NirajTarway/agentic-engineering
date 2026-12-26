"""Your workflow with a REAL model as the coder. Not checked. Run: python live.py

Settings (environment): LLM_MODEL, for example the name `ollama list` shows; LLM_BASE_URL,
default http://localhost:11434/v1; LLM_API_KEY only for a hosted service, which may cost money.
It runs code that a model wrote, on your computer: use a container or a spare user (M06-04).
"""
import json
import os
import pathlib
import re
import shutil
import tempfile
import urllib.request

from flow import build, decide, start
from langgraph.checkpoint.memory import InMemorySaver


def coder(task, files, feedback):
    shown = "\n\n".join(f"# file: {name}\n{text}" for name, text in files.items())
    prompt = f"{task}\n\n{shown}\n\n" + (f"Your last version failed:\n{feedback}\n\n" if feedback else "")
    prompt += "Reply with the complete new money.py in one ```python block. Do not change the tests."
    body = {"model": os.environ["LLM_MODEL"], "temperature": 0, "max_tokens": 4000, "messages": [{"role": "user", "content": prompt}]}
    request = urllib.request.Request((os.environ.get("LLM_BASE_URL") or "http://localhost:11434/v1") + "/chat/completions", json.dumps(body).encode(),
                                     {"Content-Type": "application/json", "Authorization": f"Bearer {os.environ.get('LLM_API_KEY') or 'none'}"})
    with urllib.request.urlopen(request, timeout=600) as reply:
        text = json.load(reply)["choices"][0]["message"]["content"] or ""
    found = re.findall(r"```(?:python)?\n(.*?)```", text, re.S)
    print(f"--- the coder proposes ({'after feedback' if feedback else 'first attempt'})")
    return {"money.py": found[-1] if found else text}


if "LLM_MODEL" not in os.environ:
    raise SystemExit("Set LLM_MODEL first (see the top of this file).")
project = pathlib.Path(tempfile.mkdtemp()) / "project"
shutil.copytree("project", project)
app = build(coder, project, InMemorySaver())
result = start(app, "live", "Make every test pass.")
print("status:", result["status"], "after", result["attempts"], "attempts")
if result["question"]:
    print(result["question"]["diff"])
    name = input("Your name, to approve (empty: no): ")
    print(decide(app, "live", name or "nobody", bool(name))["status"], "in", project)
