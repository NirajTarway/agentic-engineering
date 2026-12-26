# Exercises: M10-02

Do the [lab](lab/README.md) first. Work in your own copy.

## Exercise 1 (easy): see the outage
In a Python session, call `seed()`, run the one-line rename (`ALTER TABLE customers RENAME COLUMN name TO display_name`), and use version 1. Evidence: the error, and a sentence on why no test had shown it.

## Exercise 2 (easy): a flag's life
Write the entry for a flag you would use this month, with percent, end date and owner, and say what happens on the day after the end date. Evidence: the entry and the output of `is_on` on both days.

## Exercise 3 (medium): backfill too early
Run the backfill **while** version 1 is still saving. Show a row that ends up wrong and what version 2 shows to the user. Evidence: a short script and its output.

## Exercise 4 (medium): interrupted
Stop the backfill in the middle (raise an error after the second batch), then start again. Evidence: the numbers of both runs and the proof that no row was lost or copied twice.

## Exercise 5 (hard): another change
Plan "one address field becomes street and city" in the same way. Some addresses cannot be split automatically. Evidence: the steps, the versions, what happens to the difficult rows, and the point of no return.

## Challenge
Take the last database change of a real project. Write down which versions of the code were running at each moment, and whether a rollback would have worked at each moment. Be honest about "we were lucky".

## Self-check
1. Why do two versions of the code run at the same time?
2. What do expand, migrate and contract mean?
3. Why must a backfill be idempotent?
4. Which step cannot be undone here?
5. What two things does every flag need besides on and off?

Answers are in [solutions.md](solutions.md). Try first.
