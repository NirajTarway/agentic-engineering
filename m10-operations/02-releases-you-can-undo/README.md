# M10-02 Releases you can undo: flags and two-step data changes

| | |
|---|---|
| **Objectives** | hide unfinished or risky behaviour behind a flag that has an owner and an end date; change a database so that old and new code both work at every step; recognise the step that cannot be undone, and put a person there |
| **Prerequisites** | [M10-01](../01-deploying-what-an-agent-built/README.md), [M09-03](../../m09-practice/03-brownfield-change/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, an agent tool of your choice (the lab also works without one) |

## Why it matters

In M10-01 the way back was one command, because only files changed. Data is different. If version 2 renames a column, going back to version 1 gives you a program that asks for a column that no longer exists. Agents write such changes happily: in the test there is one program and one empty database, and everything is green. In production the old and the new version run **at the same time** for a while, on a table full of real customers.

## Intuition

When a railway changes its track width, it does not tear up the track on Monday and lay the new one on Tuesday. It adds a third rail, so that both kinds of train can run. When the last old train is gone, the old rail is removed. Laying a rail is easy to undo. Removing one is not.

### The picture

Every step can be undone except the last one, so the last one waits for a person.

```mermaid
flowchart LR
  A["v1 live: reads and writes name"] --> E["Expand: add display_name"]
  E --> B["v2 live: writes both columns"]
  B --> F["v1 gone: backfill in batches"]
  F --> C{"Copy complete and equal?"}
  C -->|no| F
  C -->|yes| D["v3 live: uses display_name only"]
  D --> P{"Person approves the final step"}
  P -->|yes| X["Contract: drop name. No way back"]
```

## Concepts

1. **Two versions always overlap.** During any rollout, and after any rollback, old and new code meet the same database. So every database state must work for the version before **and** the version after.
2. **Expand, migrate, contract.** *Expand*: add the new thing next to the old one. *Migrate*: write both, copy the old data, move the readers. *Contract*: remove the old thing when nobody uses it. A rename becomes several small, boring releases.
3. **Backfill** means copying old data into the new column. Do it in **batches**, so that the table is not blocked for long, and make it **idempotent**: running it twice changes nothing more. It will be interrupted one day.
4. **Order matters.** Backfill after version 1 is gone. Otherwise version 1 changes a name in the old column only, and the new column is quietly out of date.
5. **The point of no return.** Dropping the old column destroys the way back. That step gets a waiting time, a backup you have restored once, and a person's approval (M07-07).
6. **A feature flag** is a switch in the configuration: the code is deployed, the behaviour is off. You can turn it on for some users and off again without a deployment. Rules that keep flags harmless: off by default; an unknown name is off; a stable group of users; an **owner** and an **end date**. A forgotten flag is dead code with a trap door.

**What to ask the agent for.** Not "rename the column", but: "Write only the expand step. State which versions of the app work before and after it, and how to undo it." One step per task card, one release per step.

## Walkthrough (an example)

The customer table has a column `name`. It should be called `display_name`. There are 250 customers.

1. The agent proposes `ALTER TABLE customers RENAME COLUMN name TO display_name` (example output). All tests pass. Ben asks one question: "Which version is running while this runs?" Version 1 is, and it would fail at once. Rejected.
2. **Expand:** the empty column is added. Version 1 does not notice.
3. **Version 2** goes out. It writes both columns and reads the new one, or the old one where the new one is empty. For an hour both versions run.
4. In that hour a customer whom version 2 had saved changes the name through version 1. Only the old column changes. After version 1 is gone, the check reports this row as **different**. Ben looks at it: the old column holds the newer name, so he corrects the row by hand.
5. **Backfill:** batches of 100 give 100, 100, 50, then 0. A second run gives 0.
6. The copy is complete and equal, so **version 3**, which knows only `display_name`, may start.
7. Two quiet weeks later nobody runs version 2 any more. The agent has prepared the **contract** step. Ben approves it, by name, with the date.

## In your tool

Nothing here is tool-specific. The lab uses SQLite, which ships with Python; `ALTER TABLE ... DROP COLUMN` needs SQLite 3.35 or newer ([SQLite: ALTER TABLE](https://www.sqlite.org/lang_altertable.html)). Large databases differ in what blocks a table, so check your database's documentation for each step. Features of Claude Code, Cursor or VS Code for migrations were **not checked**.

## Common mistakes

1. **Rename or drop in one step**, because the test database had only one user.
2. **Expand and contract in the same release.** Then there was no overlap, only two lines instead of one.
3. **Backfilling while the old version still writes.**
4. **One huge update** that blocks the table at noon.
5. **Flags without an end date**, until nobody knows which combinations work.
6. **"We can always restore the backup"**, said by a team that has never restored one. And a restore loses everything written since.

<details>
<summary>Optional deep dive: the overlap you still have to think about</summary>

Between steps 3 and 5 there is a small window: version 1 changes a row that version 2 has already copied. The lab finds such rows afterwards and asks a person. Other ways out: let a database trigger copy every write to the old column, or let version 2 read the **old** column until version 1 is gone, and move the reading in a further release. Each choice trades one more release against one more risk. Another detail: if the old column is declared `NOT NULL`, version 3 cannot add rows until that rule is removed, which is a small change of its own.

</details>

## Summary and key takeaways

- Old and new code **overlap**; every database state must serve both.
- **Expand, migrate, contract**: several boring releases instead of one exciting one.
- Backfill in batches, idempotent, after the old writer is gone.
- **One step cannot be undone.** Find it, delay it, and let a person approve it.
- Flags: off by default, with an owner and an end date.

## Further reading

- [Martin Fowler's site: Parallel Change](https://martinfowler.com/bliki/ParallelChange.html)
- [Pete Hodgson: Feature Toggles](https://martinfowler.com/articles/feature-toggles.html)
- [SQLite: ALTER TABLE](https://www.sqlite.org/lang_altertable.html)

## Navigation

Previous: [M10-01 Deploying what an agent built](../01-deploying-what-an-agent-built/README.md) · Module: [M10](../README.md) · Next: [M10-03 Code you can operate](../03-code-you-can-operate/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M10](../../study/interview/m10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->
