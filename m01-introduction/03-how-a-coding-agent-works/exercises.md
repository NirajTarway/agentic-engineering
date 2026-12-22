# Exercises: M01-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): draw the loop
Draw the loop as five boxes. Next to each, write the thing your agent did at that step in one of your lab runs (for example, "Act: read src/tally/expenses.py"). **Evidence:** `EX1.md` (or a photo of a drawing, with a caption for each box).

## Exercise 2 (easy): find the guess
Choose one input in the lab's comparison table where runs disagreed. Write which meaning each run chose and which you would choose. **Evidence:** `EX2.md`, three lines.

## Exercise 3 (medium): remove the ambiguity
Write a better prompt (still short) that settles what a comma means, what negative amounts do, and what happens with more than two decimals. Run it three times in fresh sessions. **Evidence:** `EX3.md`: the prompt, and whether the three runs now agree on the probe inputs (use `check.py`'s table with the new files).

## Exercise 4 (medium): measure the overload
Repeat the overloaded run twice more. **Evidence:** a table of three overloaded runs vs the three clean ones, counting the clear cases each passes. Write one sentence on whether you can conclude anything from six runs (and what you would need to be sure).

## Exercise 5 (hard): the long-session experiment
In a **single** long session, ask the agent for ten unrelated small changes to Tally in a row (commit after each). Note when instructions you gave early (for example "always add a test") stop being followed. **Evidence:** `EX5.md` with a list of the ten requests, which ones obeyed the early rule, and what you would change next time.

## Challenge
Write a **one-page "working with agent limits" guide** for a teammate: for each weakness in the lesson, one thing to do before, during and after the agent run. **Evidence:** `AGENT-LIMITS.md`, with one example from your own runs for each weakness.

## Self-check (5 questions)
1. List the five steps of the agent loop.
2. What is the context window, and name two things that go wrong when it fills up?
3. Why can the same prompt produce different programs?
4. Name three typical agent weaknesses.
5. Your agent says "all tests pass". What do you do?
