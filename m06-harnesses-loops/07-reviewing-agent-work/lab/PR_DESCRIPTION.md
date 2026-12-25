# Pull request: category report and CSV export

Branch: `agent/report-export` into `main`

Adds a per-category and per-payer report over dated expense rows, a date-range filter, and CSV export.

- `categories.py`: guesses a category from a description
- `report.py`: parse rows, filter by date range (end exclusive), totals by payer and by category, optional pandas summary
- `export.py`: write CSV, show the exported file
- tests added for parsing, filtering, totals, categories and export

**All tests pass. No new dependencies. No behaviour change to existing code.**
