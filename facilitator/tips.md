# Facilitation tips

> Not tried with a real group. These are suggestions from the course's design, not lessons learned from teaching it. Adjust and tell the maintainers what you changed.

## Keep the learners doing the thinking

- **Ask for the decision before the demo.** "What would you check first?" then show. A learner who has guessed learns more from the answer.
- **Silent writing first.** Before a discussion, two minutes of writing. It stops the loudest voice setting the answer.
- **Make the agent step optional and the verify step mandatory.** Every lab says "Agent (optional), then You verify". If a learner skips the agent, nothing is lost. If they skip the verify step, the lesson is lost.
- **Ask "what does the check say?"** instead of answering. Each failed line has a hint; teach learners to read it.
- **Ask for evidence, not confidence.** "How do you know?" is the question of the whole course.
- **Do not fix their spec.** Ask a question that makes the gap visible ("what test would fail this?").
- **Count your own talk.** If you are speaking more than a quarter of the session, add lab time.

## Running a live agent demo in front of a group

Agents are unpredictable, which is the lesson and also a risk.

1. **Rehearse the exact task** once, in a clean copy. Know roughly what a good run looks like.
2. **Set permissions the way you want learners to** (ask before running commands, no network). Say aloud when the tool asks for permission and what you decide.
3. **Commit first.** Show `git status` at the start and `git diff` at the end: it is the safety net you teach.
4. **Narrate your checks, not the agent's chatter.** "I will run the tests myself", "I will read the diff before the description".
5. **Have a fallback**: a prepared result, or do the step by hand. Every kit has a "when the demo goes wrong, use it" line.
6. **Make the failure the lesson.** If the agent is wrong, say "good: now what evidence shows that?" Do not apologise for the tool.
7. **Never put real keys, private repositories or personal data on the screen.** Use the labs' fake keys. If a secret appears, say so and rotate it: it is also a teachable moment.
8. **Keep it short.** Ten minutes of demo, then the learners do it.

## Learners at different speeds

- **Fast learners:** give the exercise "challenge" item, or ask them to *break* the lab (plant a defect and see whether the check notices), or to help a neighbour *by asking questions*, not by showing the answer.
- **Slow learners:** agree the minimum for the session (the lab through the first ✔ you choose) and let them continue at home. Offer to pair them with someone who explains by questioning.
- **Skip-tests:** M01-01 has one. If you add others, keep them 12 questions and 11 to pass.
- **Late joiners:** send the readiness script and the first lab; do not repeat the opening.
- **Do not wait for everyone.** Ask learners to put a sticky note, a message or a hand up when they reach a checkpoint, and move on when most have.

## Different tools in the room

- Ask each learner to name their tool and what it asks permission for.
- Do not demonstrate in a tool most people do not use, unless you say what is *the same* in theirs.
- When a feature is missing in someone's tool, use the lesson's fallback (separate sessions instead of sub-agents, a Git hook instead of a tool hook, a script instead of a skill).
- Treat tool specifics as perishable: each lesson says when its tool details were checked, and some say they were not. Look at the tool's current documentation the day before.

## Common questions, with honest short answers

**"Will the agent replace me?"** Nobody knows for sure. What the course teaches is what you can do whatever happens: specify precisely, check independently, review with evidence, and be answerable for what ships. Those skills matter whether the agent is a little better or much better.

**"Which tool is best?"** There is no evidence-based answer that holds for everyone, and tools change monthly. Compare on *your* tasks with a fixed set and hidden checks (M06-08), look at what each tool is allowed to do (M06-04), and pick the one you can verify. The course works with any.

**"Why not just let it run?"** You can, for throwaways. For anything others depend on, an unreviewed agent run is a bet you cannot see (M04-01).

**"Isn't this slower than just prompting?"** Sometimes, at first. The first spec is slow; the tenth is fast. The aim is fewer surprises, not fewer keystrokes. Measure it (M08-02) rather than argue.

**"Do I really have to read all the code?"** You have to be able to explain what you merge (M04-04). Read the diff, run the tests, read what the tests assert. How deep depends on the stakes.

**"Can the agent write the tests?"** It can draft them. You decide what they should check, and you need to see them fail (M06-01). Tests written by the agent from its own code can only agree with it.

**"Is it safe to give it my credentials?"** Not by default. Keep secrets outside its reach, grant least privilege, and read M08-01.

**"The agent gave me a different answer than yesterday."** Yes: output varies. That is why checks, not memory of what worked, are the base of trust.

## Troubleshooting: the first ten problems

| # | Symptom | Likely cause | What to try |
|---|---|---|---|
| 1 | `python: command not found` or the wrong version | Python not installed, or `python` vs `python3` | `python3 --version`; on Windows the `py` launcher (`py -3.12 --version`); install 3.11+ |
| 2 | `No module named pytest` (or ruff, mypy) | the virtual environment is not active, or the packages were installed elsewhere | activate the venv; `python -m pip install -r requirements.txt`; use `python -m pytest`, not bare `pytest` |
| 3 | PowerShell: "running scripts is disabled" when activating | execution policy | `Set-ExecutionPolicy -Scope Process RemoteSigned` for that window, or use `cmd`, or skip activation and call `.venv\Scripts\python.exe` directly |
| 4 | `ModuleNotFoundError: No module named 'tally'` | the project is not installed (src layout) | `pip install -e .` from the project folder (or the lab's setup step) |
| 5 | Git warns "LF will be replaced by CRLF" | Windows line-ending setting | harmless here; the checks normalise line endings. Do not "fix" it mid-lab |
| 6 | `git commit` asks who you are | no identity configured | set a *local* throwaway identity for the lab repository (`git config user.name`, `git config user.email` without `--global`) |
| 7 | the agent keeps asking permission | the tool's default | that is the safe default: decide per action (M06-04); do not choose "always allow" in a demo |
| 8 | `check.py` shows a ✘ you cannot explain | a protected file edited, or the wrong folder | run it from the lab folder; read the hint; restore protected files from the original lab |
| 9 | CI "does not run" | the workflow file is not in `.github/workflows/`, YAML indentation, or Actions disabled on a fork | use `ci_local.py` (M06-05) to rehearse; check the Actions tab; fix indentation |
| 10 | `pip install` fails or hangs | proxy, offline, or an old pip | `python -m pip install --upgrade pip`; check the network; run `readiness.py` |

If a learner is stuck for more than ten minutes, pair them with a neighbour or look together at the *first* error message (not the last).
