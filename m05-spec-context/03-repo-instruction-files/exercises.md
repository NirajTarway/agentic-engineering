# Exercises: M05-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): cut it down
Take this instruction and shrink it to the one or two lines that matter: *"Please always write clean, well-documented, high-quality, maintainable code following best practices, run the tests regularly, and be careful with money because floats are imprecise, and try to avoid touching files that are generated."* **Evidence:** `EX1.md`: your version, and what you deleted and why.

## Exercise 2 (easy): find the lie
Read your `AGENTS.md` as if you were a new agent. For each command and path, run or open it. **Evidence:** `EX2.md`: a table of each, and whether it was true.

## Exercise 3 (medium): follow-rate
Give the agent a *different* small task in the same project (for example, a function that sums a list of cents). Check which `AGENTS.md` rules it followed and which it ignored. **Evidence:** a table: rule, followed (yes/no), evidence (file or command).

## Exercise 4 (medium): the tool file
Create your editor's thin pointer file (or confirm yours reads `AGENTS.md` directly). Test that the agent really sees it: ask it "what is the test command for this project?" in a fresh session, without mentioning the file. **Evidence:** the question, the answer, and the file you created or the setting you relied on.

## Exercise 5 (hard): rule or check?
Pick the rule from your file whose breaking would hurt most. Write a **check** that fails when it is broken (a short script, a test, or a line in `check.py` style). **Evidence:** the script, run once on a good tree (pass) and once on a deliberately broken tree (fail).

## Challenge
Write an `AGENTS.md` for a **real project of yours**: under 60 lines, with commands, rules, architecture notes and nevers. Run one real task with and without it (fresh sessions, reset between) and record the difference. **Evidence:** the file, both diffs, and a paragraph on what the file did and did not change.

## Self-check (5 questions)
1. What is an instruction file, and when does the agent read it?
2. Name three things that belong in one and three that don't.
3. Why is one shared `AGENTS.md` with thin pointers better than three copies?
4. How do you test that an instruction file works?
5. Why is "never edit existing tests" better enforced by a check than by an instruction?
