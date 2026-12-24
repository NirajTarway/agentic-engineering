# Tally API: the customer's contract (do not edit)

A small HTTP service over the Tally library. JSON in, JSON out, `Content-Type: application/json`. It must start with

```
python -m tally.api --port 8765 [--data tally-api.json]
```

and must use only the Python standard library plus `tally` itself. Without `--data`, state is kept in memory; with `--data FILE`, every successful change is saved to FILE (the same format the CLI uses) and a restart on the same file sees the same expenses. Money is whole cents (ints).

| Request | Success | Failure |
|---|---|---|
| `GET /health` | `200` `{"status": "ok"}` | |
| `GET /expenses` | `200` `{"expenses": [{"payer", "description", "amount_cents"}, ...]}` in the order added | |
| `POST /expenses` with `{"payer", "description", "amount_cents"}` | `201` and the new expense as JSON | `400` `{"error": "<message>"}` for: invalid JSON, a missing field, `payer` or `description` not text, `amount_cents` not a whole number (a string, a float or a boolean count as wrong), a blank `payer`, `amount_cents` zero or negative |
| `GET /balances?people=Asha,Ben,Cy` | `200` `{"balances": {"Asha": 1200, ...}}` (the library's `balances`; they add up to 0). If `people` is left out, use everyone who has paid, sorted by name | `400` `{"error": ...}` if a payer is not in `people`, or `people` is empty |
| any other path | | `404` `{"error": "not found"}` |
| a known path with the wrong method (for example `DELETE /expenses`) | | `405` `{"error": "method not allowed"}` |

Every response, including errors, is JSON. The server must never crash on bad input.
