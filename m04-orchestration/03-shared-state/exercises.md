# Exercises: M04-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): what was missing?
In which session did the agent most need something that was not in the notes? **Evidence:** the session, what was missing, and the line you added to the notes.

## Exercise 2 (easy): shrink it
Cut `PROGRESS.md` entry for session 1 to half its length without losing anything the next session needs. **Evidence:** before and after.

## Exercise 3 (medium): the stale note
Plant a wrong note (say "S2 is done" when it is not) and start a fresh session. What happens? **Evidence:** the result, and a rule you would add to catch it (hint: the code and tests outrank the notes).

## Exercise 4 (medium): decision records
Write a one-page decision record for D1 with context, the options, the choice and what would make you revisit it. **Evidence:** the page. When is a line in `PLAN.md` enough, and when do you need a page?

## Exercise 5 (hard): two agents, one log
Run S1 for two different features (two branches) with agents that both append to `PROGRESS.md`. What conflicts appear, and how would you structure the files to avoid them? **Evidence:** the conflict and your redesign (for example, one log file per task or branch).

## Challenge
Introduce this pair of files in a real project for a week. Measure how often a fresh session needed an explanation from you that was not in the notes. **Evidence:** a tally and the three most useful lines you added.

## Self-check (5 questions)
1. Why do agents need a written place for shared state?
2. What must a hand-off entry contain?
3. Why keep the notes short?
4. Which is the source of truth, the notes or the code? Why?
5. What should happen when a session finds the notes wrong?
