# Lab: trace one lesson from request to commit

You will read the public history of a real project built with an agent, **AI Odyssey** (<https://github.com/NirajTarway/ai-odyssey>), and map what it shows onto the course. The commit messages you need are copied into `evidence/COMMITS.md`, so the lab works offline; the repository itself is the source of truth and worth opening in a browser.

**The rule of the lab: say only what the evidence shows.** Where it shows nothing, write "not shown". Inventing internal details is the one thing this lab marks as wrong.

## Setup

```bash
python check.py
```

**What you should see:** `check.py` ends with `3/10 checks passed` (the evidence file is intact; nothing is written yet).

## Steps (about 90 minutes of the lesson's 3 to 4 hours)

1. **You:** read `evidence/COMMITS.md` once, start to finish. Then open the repository in a browser, find the lesson you will trace (one of the three), and look at its folder: the README, the notebooks, the exercises.
2. **You:** copy `CASE_STUDY.template.md` to `CASE_STUDY.md`. Name the commit you trace (`f699bb6`, `21fe6dd` or `568860a`).
3. **You:** fill in the eight SDLC phases. For each, name the course **practice** it shows (spec-first, context engineering, harness, loop, checkpoint, orchestration, risk), **quote** the evidence exactly (5+ words, in double quotes) and write your **reading** in your own words. Where the history does not show a phase, write `Evidence: not shown` and what you would expect to see. At least five phases need a real quote.
4. **You:** from the four later fix commits, pick two. For each: the hash, an exact quote, what went wrong, and which practice would have caught it earlier.
5. **You:** propose two improvements to the project's harness. Each must be concrete, tied to a course practice, and say how you would know it worked.
6. **You:** write what the repository does not show.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `10/10 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ you traced one of the three lesson commits | the Commit line must contain one of the three hashes |
| ✘ every phase names one of the course practices | each phase needs a `Practice:` line using the exact words |
| ✘ at least five phases quote the evidence exactly | your quote does not match `evidence/COMMITS.md`: copy it exactly (line breaks do not matter) |
| ✘ two problems found after the fact | each needs a fix-commit hash from the evidence, an exact quote and 30+ words |
| ✘ two improvements | 20+ words each, naming a practice |

## Honest limits

A commit history is a thin slice of how work was done. It shows outcomes and what the author chose to write down; it does not show prompts, attempts or time. A case study from it can illustrate the course; it cannot prove that the practices *caused* the results.
