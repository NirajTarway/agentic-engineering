# Maintainer tools

`python tools/validate_course.py` runs, for every lesson, the required-files check, the **starter must fail with the documented score** check, a relative-link check and a key-like-string scan. It checks up to four labs at a time, takes a minute or two and needs `pytest`, `ruff` and `mypy` installed in the Python that runs it (some starter scores depend on them). It puts each lab's own `src/` on `PYTHONPATH`, which stands in for the `pip install -e .` a learner does. The same script runs in GitHub Actions on every push (`.github/workflows/validate.yml`).

**What it does not do:** it does not run the reference solutions (they are written into each `solutions.md` for learners to compare, not stored as runnable folders), and it does not check tool-specific facts (editor and CI action versions), which change and carry a "Checked on" date or a "not checked" note in the lesson. Re-verify those by hand before relying on them.

When you change a lab's `check.py` (and so its starter score), update the `EXPECTED` table in the script and the number in the lab README.

**Slides:** `python tools/build_slides.py` turns the outlines in `facilitator/slides/*.md` into HTML decks and adds each lesson's diagram. Run it after changing an outline or a diagram; CI runs it with `--check` and fails if a deck is out of date.

**Honest limit:** the script has run on Windows (by hand) and on Linux (GitHub Actions). It has not run on macOS.
