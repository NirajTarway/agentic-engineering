# Exercises: M10-03

Do the [lab](lab/README.md) first. Work in your own copy.

## Exercise 1 (easy): the review you should have done
List every problem of the original `service.py`, each with the line and the harm. Which one would your tests have found? Evidence: the list.

## Exercise 2 (easy): fix the cause
Now that the error is visible, decide what the average of an empty group should be, write it into the spec as an acceptance criterion, and fix it with a test first. Evidence: the criterion, the red test, the green test.

## Exercise 3 (medium): operability criteria for your project
Write five acceptance criteria for operability for something you own, and turn two of them into tests. Evidence: the criteria and the test run.

## Exercise 4 (medium): an agent reads the log
Give your agent `logtool.py` and the question "what is broken, since when, for whom?". Compare the answer with yours, and with an attempt in which it gets the raw file. Evidence: both answers and which statements you could verify.

## Exercise 5 (hard): when to wake somebody
Define an alert for `/average` on this log: threshold, window, and the smallest number of requests. When would it have fired, and would it have fired falsely before release 2.4.0? Evidence: a script and its output.

## Challenge
Take the last incident of a real project and ask: which single event field would have saved the most time? Add it, and write the runbook page that uses it.

## Self-check
1. Why is a swallowed error worse than a crash?
2. What belongs in the event of a request, and what never?
3. Why does the release belong in every event?
4. What are the five parts of a runbook?
5. How do you know that a runbook works?

Answers are in [solutions.md](solutions.md). Try first.
