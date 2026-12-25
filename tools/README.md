# Maintainer tools

`python tools/validate_course.py` runs, for every lesson, the required-files check, the **starter must fail with the documented score** check, a relative-link check and a key-like-string scan. It takes about two minutes. The same script runs in GitHub Actions on every push (`.github/workflows/validate.yml`).

**What it does not do:** it does not run the reference solutions (they are written into each `solutions.md` for learners to compare, not stored as runnable folders), and it does not check tool-specific facts (editor and CI action versions), which change and carry a "Checked on" date or a "not checked" note in the lesson. Re-verify those by hand before relying on them.

When you change a lab's `check.py` (and so its starter score), update the `EXPECTED` table in the script and the number in the lab README.

**Honest limit:** the script was run on Windows only. The GitHub Actions workflow has **not yet been run on Linux**; if its first run fails, read the log. Starters that start servers or build git repositories are the likeliest to need small fixes.
