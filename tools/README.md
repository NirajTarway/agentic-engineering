# Maintainer tools

`python tools/validate_course.py` runs, for every lesson, the required-files check, the **starter must fail with the documented score** check, a relative-link check and a key-like-string scan. It checks up to four labs at a time, takes a minute or two and needs `pytest`, `ruff` and `mypy` installed in the Python that runs it (some starter scores depend on them). It puts each lab's own `src/` on `PYTHONPATH`, which stands in for the `pip install -e .` a learner does. The same script runs in GitHub Actions on every push (`.github/workflows/validate.yml`).

`python tools/check_solutions.py` is the other half: it takes the answer each `solutions.md` publishes (and the capstone's reference), puts it into a temporary copy of the lab, and requires `check.py` to pass with the score the lesson claims. A learner who copies the published answer therefore gets the promised result. It needs `pytest ruff mypy build hypothesis`, and a network connection for the packaging labs in M01. A full run takes a few minutes; give parts of paths to run only some labs (`python tools/check_solutions.py m05 m06`). If a lab needs more than copying files, its steps are the function named after it (`m0501` is M05-01).

**What they do not do:** they do not check the numbers quoted in exercise answers, or tool-specific facts (editor and CI action versions), which change and carry a "Checked on" date or a "not checked" note in the lesson. Verify those by hand before relying on them.

When you change a lab's `check.py` (and so its starter score), update the `EXPECTED` table in the script and the number in the lab README.

**Slides:** `python tools/build_slides.py` turns the outlines in `facilitator/slides/*.md` into HTML decks and adds each lesson's diagram. Run it after changing an outline or a diagram; CI runs it with `--check` and fails if a deck is out of date.

**Honest limit:** the script has run on Windows (by hand) and on Linux (GitHub Actions). It has not run on macOS.
