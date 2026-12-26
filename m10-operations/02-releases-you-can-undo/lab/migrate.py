"""Rename customers.name to display_name in steps that old and new code survive."""


def _columns(con):
    return [row[1] for row in con.execute("PRAGMA table_info(customers)")]


def expand(con):
    raise NotImplementedError("add the empty column display_name; a second run changes nothing")


def backfill(con, batch=100):
    raise NotImplementedError("copy at most batch rows whose display_name is empty; return how many")


def copy_problems(con):
    raise NotImplementedError("{'empty': ids, 'different': ids}")


def can_start_v3(con, live):
    raise NotImplementedError("v1 is gone and the copy has no problems")


def contract(con, live):
    raise NotImplementedError("the final step: drop name, or RuntimeError with the reason")
