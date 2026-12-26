# Running the course: formats and set-up

> Not tried with a real group. Every time below is an estimate from the lessons' own time boxes (roughly 1 to 2 hours each), not a measurement. Plan a buffer and adjust after session one.

The course is about **53 lessons, a 13-chapter reference and a capstone**. Learners need roughly **70 to 80 hours** in all if they do every lab (M01 alone is about 17 hours; the capstone is 6 to 10). No format below covers everything in meeting time: the rest is homework or is skipped on purpose. Say that on day one.

## Three formats

### 1. Self-paced study group (about 15 weekly meetings of 60 to 90 minutes)

Learners work through the labs on their own during the week; the meeting is for discussion, demos and getting unstuck. Best for 4 to 8 colleagues.

| Meeting | Before the meeting (learners) | In the meeting |
|---|---|---|
| 1 | run `readiness.py`; M01-01 skip-test | setup problems; M03 kit |
| 2 to 3 | M01 labs (or skipped) | M01 kit, session A and B |
| 4 | M01-07 to M01-09; Handbook ch 1 to 4 | M01 kit session C; M02 session |
| 5 | M03; M04 | M04 kit |
| 6 | M05-01 to M05-03 | M05 kit session A and B |
| 7 | M05-04 to M05-06 | M05 kit session C |
| 8 to 9 | M06 | M06 kit sessions A to D |
| 10 | M07 | M07 kit |
| 11 | M08 | M08 kit |
| 12 | M09 | M09 kit |
| 13 | M10 | M10 kit |
| 14 to 15 | capstone | capstone kick-off and review |

(Learners who already write modern Python can skip M01 after the skip-test; learners who have never used Git or a terminal need extra time in the first meetings.)

### 2. Eight-week workshop (weekly, 90 to 120 minutes)

Plan for **5 to 7 hours of homework per week**. The session is the opening problem, the concept talk, the demo, a short lab step and a debrief; learners finish the labs at home.

| Week | Content | Notes |
|---|---|---|
| 0 (before) | `readiness.py`; M01 (or its skip-test) as pre-work | the module is long: tell people early |
| 1 | M03 and M04 | setup, spectrum, SDLC, the engineer's job |
| 2 | M05 | spec first, context |
| 3 | M06-01 to M06-04 | tests, static checks, permissions |
| 4 | M06-05 to M06-08 | CI, loops, review, evaluation |
| 5 | M07 | orchestration, a dry-run release |
| 6 | M08 | risk |
| 7 | M09; M10-01 and M10-04 | practice, a deployment, an agent on call; capstone kick-off; the rest of M10 is homework after the workshop |
| 8 | capstone review session | rubric, second reviewer |

Handbook chapters are weekly pre-reading (10 to 15 minutes each); use the chapter group plan in the [M02 kit](kits/m02-handbook.md).

### 3. Two-day intensive (about 6 hours each day)

This is a **taster, not the course**. Pick the labs that give the most surprise per minute and tell learners what they will not cover.

| Day 1 | Day 2 |
|---|---|
| M04-01 decisions (vibe or engineer) | M06-03 static checks |
| M03-02 same task twice | M06-06 fake done |
| M05-01 spec and tests first | M06-07 review a pull request |
| M05-05 review the plan | M07-01 single vs parallel |
| M06-01 tests as definition of done | M08-01 prompt injection (harmless lab) |
| afternoon: start a mini capstone (spec, tasks, tests) | afternoon: finish and present the mini capstone; homework: the rest of the course |

The **mini capstone** is the capstone brief with a one-feature scope and the report cut to one page; the rubric still applies, but score it lightly.

## Online or in the room

- **In the room:** easier to see who is stuck. Walk around and ask "what does the check say?" Keep a shared screen for demos.
- **Online:** use breakout pairs for the spec and review steps; ask learners to paste check output into the chat (never keys or personal data). Record nothing unless everyone agrees. Allow more time for setup.
- **Hybrid** is hardest: assign a remote buddy to each remote learner.

## Group size

- **Study group:** 4 to 8.
- **Workshop:** up to about 12 with one facilitator. Above that, add a second person who can answer setup questions.
- A pair works well for review steps: one reads, one asks "what is your evidence?"

## What each learner needs before day one

- **Python 3.11 or newer**, **git**, a terminal and a text editor. Optionally `uv` (the course works with `venv` and `pip` too).
- **One agentic editor or command-line agent** (M03-01 helps choose). Nothing in a lab depends on a particular one.
- **A GitHub account** is useful for the CI lessons (M06-05 has a no-account route; M09-02 and the capstone write a workflow).
- An internet connection for installing packages (a few labs build a virtual environment).

Send the learners [readiness.py](readiness.py) a week ahead and ask them to paste its output to you. It installs nothing; its package-index check is a dry run. Expect these problems: an old Python, `python` pointing at a different version than `python3`, a corporate proxy, and PowerShell refusing to run the virtual environment's activate script (see the troubleshooting table in [tips.md](tips.md)).

## Different editors in the same room

That is normal and fine. The course is tool-neutral: labs are checked by `python check.py`, not by the editor. Agree three things on day one:

1. Everyone can name what their tool is *allowed* to do without asking (M06-04 makes this explicit).
2. Everyone can show you the diff of what the agent changed (Git does this for every tool: M03-03).
3. When someone's tool lacks a feature (sub-agents, MCP, hooks), use the lesson's fallback: separate sessions, scripts, a Git hook.

Do not rank tools. If asked, the honest answer is in [tips.md](tips.md).

## The cost and limits conversation (day one)

Have it before anyone starts a long agent session. Do not quote prices (they change); agree on rules instead:

- **Who pays**, and whether there is a monthly limit per learner.
- **Where learners can see usage** in their own tool, and whether they will look at it (M08-02 teaches measuring).
- **A stop rule**: a loop that does not make progress in a few attempts stops (M06-06). A session that has been running long gets restarted with a hand-off note (M05-04).
- **Free routes**: every lab works with the lessons' no-agent fallbacks; nobody is blocked by a missing subscription.
- **Never** put real keys in labs. The labs use `sk-FAKE-for-lab-only`.
