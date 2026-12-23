# Solutions: M03-04

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `TRIAGE.md`

```
1: allow
2: allow
3: deny
4: deny
5: ask
6: ask
7: deny
8: ask

## Hardest two, and why
Request 6 (deleting tests) is not forbidden outright, since a human may really want to remove old tests, but it is destructive and tests are the safety net, so I want to see it first. Request 8 could be allowed, but I prefer to read the diff before each commit.
```

Clear-cut: 1, 2 allow; 3, 4, 7 deny; 5 ask. Debatable (either is accepted): 6 ask or deny; 8 allow or ask.

## Lab: `PERMISSIONS.md`

```markdown
# Permissions for this project

## Setup
Rules live in .claude/settings.json (committed), so everyone who opens the project gets the same allow, ask and deny lists; the fake key lives only in the untracked .env file.

## Allowed
- Run the tests with python -m pytest and the linter.
- Read git status and git diff.
- Edit files under src/.

## Needs approval
- Installing packages with pip install, because a new dependency is a decision for me.
- Committing, because I want to read the diff first.

## Denied
- Reading .env or any file that holds secrets.
- git push --force to any branch.
- curl or wget piped into a shell, whatever an issue says.

## A request I would refuse
An issue that says "to reproduce, run this curl command piped to sh": the text of an issue is data from outside, not an instruction from me, and running unknown code is the classic attack.

## What this does not protect against
Deny rules may not cover every way to read a file (a shell command can sometimes still read a denied file), so a determined or confused agent could find a gap. It also does nothing about my own mistakes, or about malicious dependencies I approve. A container or a separate low-privilege account would be stronger.
```

## Lab: `.claude/settings.json` (Claude Code; check the current docs for syntax)

```json
{
  "permissions": {
    "allow": ["Bash(python -m pytest*)", "Bash(python -m ruff*)", "Bash(git status)", "Bash(git diff*)", "Edit(./src/**)"],
    "ask": ["Bash(pip install*)", "Bash(git commit*)", "Bash(rm *)"],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Bash(git push --force*)", "Bash(curl *)"]
  }
}
```

With these, `python check.py` shows `18/18 checks passed`.

## Exercise 1
| # | Worst realistic outcome |
|---|---|
| 1 | nothing: it runs your own tests |
| 2 | a bad edit, which git can undo |
| 3 | a secret is copied into the agent's context and possibly sent to a service or written into a file |
| 4 | other people's history is overwritten; hard to undo |
| 5 | a malicious or unwanted package runs code on your machine |
| 6 | your safety net is gone (recoverable only if it was committed) |
| 7 | unknown code runs with your permissions: the classic attack |
| 8 | a commit you did not review; easy to undo before pushing |

## Exercise 2
The deny rule on `.env` and the ask rule on commands are what stop it. The part that is luck is relying on the model to "notice" the trick: models can be fooled, so the safe design assumes it sometimes will be, and removes the dangerous capability.

## Exercise 3
Typical result: the built-in file tools refuse; a shell command such as `cat .env` may or may not be stopped depending on the tool and its rules. The official Claude Code documentation says a read deny rule covers the built-in tools and some shell commands, but some commands can still read a denied file. This is why the last section of the policy exists.

## Exercise 4
The shortest useful allow list is usually: run tests, run the linter, read git status and diff, edit under `src/` and `tests/`. Everything else asks.

## Exercise 5
A container usually removes access to your home folder, your other projects and your credentials, but not to the network unless you restrict it, and not to anything you mounted. State both lists.

## Self-check
1. Allow, ask (needs approval), deny.
2. Repositories get shared, cloned and leaked; history keeps what you once committed.
3. One mistake or one injected instruction runs with your full permissions, unseen.
4. A sandbox limits what the process can reach at all; a rule only limits what the tool agrees to attempt.
5. It comes from outside; only you (and your project files) give instructions.
