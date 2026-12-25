# Exercises: M01-07

1. **Read a diff before committing.** In the lab repository (or any scratch repo), change two files. Run `git diff`, then `git add -p` and stage only one of the two changes. Evidence: the output of `git status --short` before and after, and one sentence on why staging in parts gives better history.
2. **Undo safely.** On a scratch branch, make a commit you regret. Undo it in two ways: `git reset --soft HEAD~1` (a commit you have not pushed) and `git revert HEAD` (a commit you have pushed or shared). Evidence: `git log --oneline` after each, and when you would use which.
3. **Find a leak.** In a scratch repo, commit a file containing `sk-FAKE-for-lab-only`, delete it in the next commit, and run `git log --all -S "sk-FAKE-for-lab-only" --oneline`. Evidence: the output, and an explanation of why "the file is gone" and "the key is gone" are different statements.
4. **Review an agent's commit.** Ask an agent to "fix the bug and commit". Evidence: `git show --stat` of what it committed, with a verdict: one logical change? A specific message? Anything that should not be there (generated files, `.env`, unrelated edits)?
5. **Challenge: a pull-request description.** Using the `add-search` branch, write the description you would put on a pull request (what, why, how tested, what to look at first, what is *not* in this change). Evidence: the text, and the output of `git diff main..add-search --stat` that backs each claim.

## Self-check

1. Why make small commits with specific messages, especially when an agent writes the code?
2. What is the difference between `git reset --soft` and `git revert`, and which is safe on pushed history?
3. Why is adding `.env` to `.gitignore` *after* committing it not enough?
4. A key was pushed to a public repository. What is the first thing you do?
5. What should you check in an agent's commit before you push it?
