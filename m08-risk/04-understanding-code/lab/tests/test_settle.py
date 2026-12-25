from tally.settle import Payment, compute_balances, format_plan, settle_payments, settle_up


def test_simple_dinner():
    plan = settle_payments([Payment("Ann", 3000, ("Ann", "Ben", "Cy"))])
    assert format_plan(plan) == "Ben pays Ann 10.00\nCy pays Ann 10.00"


def test_balances_add_to_zero():
    b = compute_balances([Payment("Ann", 1001, ("Ann", "Ben", "Cy")), Payment("Ben", 500, ("Ann", "Ben"))])
    assert sum(b.values()) == 0


def test_square_group():
    assert format_plan(settle_up({})) == "everyone is square"
