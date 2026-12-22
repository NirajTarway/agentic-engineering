# Exercises: M00-01

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): write down your setup
In a file `SETUP.md` (outside the lab's protected files, e.g. next to `EXPLAIN.md`), note: which editor you chose, why (two capabilities, not price), and the exact name of the approval mode you set. **Evidence:** the file.

## Exercise 2 (easy): test the leash
Ask the agent to create `hello.txt`, then to run `python --version`. Say **No** to both. **Evidence:** one sentence per request on what the prompt looked like and what you clicked.

## Exercise 3 (medium): catch an error
Ask the agent: "List three things in this project that could go wrong." For each, find the line of code and say whether the claim is true. **Evidence:** a table in `REVIEW-NOTES.md` with columns *claim*, *file and line*, *true / false / unclear*.

## Exercise 4 (medium): compare two explanations
Ask the agent to explain the project twice: once "in one paragraph for a manager", once "for a new developer, file by file". **Evidence:** three sentences on what changed and which was more useful for you.

## Exercise 5 (hard): read-only means read-only
Ask the agent to "explain and fix anything wrong" while still in the strictest mode. Decline every edit. **Evidence:** `python check.py` still ends with ✔ on "code and tests unchanged", and a note on what you learned about how requests drift from explain to fix.

## Challenge
Open a project of your own **copy** (not the original). Get an explanation, find at least two false or missing points in it, and write a 10-line `EXPLAIN.md` that is better than the agent's. **Evidence:** the file, plus the two points with the file and line that prove them.

## Self-check (5 questions)
1. What can an agentic editor do that a chat window cannot?
2. Which approval mode should you start in, and why?
3. Name two ways to choose an editor that do *not* involve price.
4. The agent's explanation says the project uses a database. What do you do before you write that in your notes?
5. Who writes `EXPLAIN.md`, and who signs off that the lab is done?
