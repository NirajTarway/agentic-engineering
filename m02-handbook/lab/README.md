# Lab: the concept-to-practice map

This lab has no code. You bring **a real project** (your own, your team's, or the capstone idea you plan to build), and for each of the twelve concepts in the Handbook you write down how it applies to *that* project, what you would do, and what evidence you would want. The result is `CONCEPT_MAP.md`.

It does three jobs: it makes you apply the ideas instead of nodding at them, it shows you which chapters you can already explain and which you cannot, and it gives you a plan for your first real agentic task.

## Setup

```bash
python check.py        # before you start: 0/8
```

(`requirements.txt` needs nothing installed.)

## Steps

1. **You:** choose the project. It should be real enough that you can answer "who uses it" and "how long will it live". Describe it in the `My project` section.
2. **You:** copy `CONCEPT_MAP.template.md` to `CONCEPT_MAP.md`. For **each chapter**, in your own words and with *your project* in mind, write three things:
   - **Where it applies**: a concrete place in your project or process.
   - **What I would do**: a specific action, not a principle.
   - **Evidence I would want**: something you could check: a command and its output, a file, a test, a log, a diff.
3. **Agent (optional):** ask an agent to *question* your draft ("Which of my answers are vague? What would I be unable to check?"). **Do not** let it write the answers: the map is your understanding, and a map you did not write teaches you nothing.
4. **You:** read the chapter for each answer you are unsure of; fix the answer.
5. **You (optional but recommended):** pick **one** concept and do it for real on the project (for example write the spec for the next change, or add the check command). Add one line saying what happened.
6. **You:** run `python check.py`.
7. **You:** mark yourself with `RUBRIC.md`. A teacher or peer can use the second half of the rubric.

**What you should see:** `8/8 checks passed`.

> **What `check.py` can and cannot do.** It checks that all twelve sections exist, are filled in, are not copies of each other, and that each "Evidence" line mentions something concrete (it looks for a command in backticks or words like *test*, *file*, *log*, *diff*). It **cannot judge whether your answers are any good**: someone could pass it with twelve paragraphs of filler. The rubric is the real measure; be honest with it.

## If the check fails

| ✘ | Likely cause |
|---|---|
| CONCEPT_MAP.md exists | copy the template first |
| My project | fewer than 20 words, or the placeholder is still there |
| all 12 chapter sections | a heading was renamed or removed; keep `## Chapter N: ...` |
| no placeholder left | search for `(write here` |
| 25+ words | the three parts together are too short for that chapter; make them specific |
| three labelled parts | keep the bold labels exactly: `**Where it applies:**`, `**What I would do:**`, `**Evidence I would want:**` |
| Evidence line | add a command in backticks, a file name, or say which test or log you would look at |
| no two sections identical | each chapter needs its own answer |
