"""Reference tests for settle_up. NOT shown to the agent while it works (see lab README).

They check the behaviour any sensible spec would require; they do not check which
payments are chosen when several answers are valid.
"""
import copy
import itertools

import pytest

from tally.settle import settle_up

CASES = [
    {"A": 1000, "B": -1000},
    {"A": 2000, "B": -500, "C": -1500},
    {"A": 1000, "B": 1000, "C": -1000, "D": -1000},
    {"A": 5, "B": 7, "C": -3, "D": -9},
    {"A": 1, "B": 0, "C": -1},
    {"A": 333, "B": 333, "C": 334, "D": -500, "E": -300, "F": -200},
]


def apply(balances, payments):
    left = dict(balances)
    for payer, receiver, cents in payments:
        left[payer] += cents      # paying reduces what you owe
        left[receiver] -= cents   # receiving reduces what you are owed
    return left


@pytest.mark.parametrize("balances", CASES)
def test_payments_settle_everyone_exactly(balances):
    assert set(apply(balances, settle_up(balances)).values()) == {0}


@pytest.mark.parametrize("balances", CASES)
def test_every_payment_is_sensible(balances):
    for payer, receiver, cents in settle_up(balances):
        assert isinstance(payer, str) and isinstance(receiver, str) and type(cents) is int
        assert cents > 0
        assert payer != receiver
        assert balances[payer] < 0 and balances[receiver] > 0  # debtors pay, creditors receive


@pytest.mark.parametrize("balances", CASES)
def test_never_more_than_people_minus_one_payments(balances):
    people = [n for n, b in balances.items() if b != 0]
    assert len(settle_up(balances)) <= max(len(people) - 1, 0)


def test_two_people_need_exactly_one_payment():
    assert len(settle_up({"A": 1000, "B": -1000})) == 1


def test_obvious_pairs_need_only_two_payments():
    assert len(settle_up({"A": 5, "B": -5, "C": 7, "D": -7})) == 2


@pytest.mark.parametrize("balances", [{}, {"A": 0}, {"A": 0, "B": 0}])
def test_nothing_to_settle_means_no_payments(balances):
    assert settle_up(balances) == []


def test_balances_that_do_not_add_up_are_rejected():
    with pytest.raises(ValueError):
        settle_up({"A": 100, "B": -50})


def test_input_is_not_changed():
    balances = {"A": 2000, "B": -500, "C": -1500}
    before = copy.deepcopy(balances)
    settle_up(balances)
    assert balances == before


@pytest.mark.parametrize("balances", CASES)
def test_same_answer_however_people_are_listed(balances):
    expected = settle_up(balances)
    for order in itertools.islice(itertools.permutations(balances), 6):
        assert settle_up({name: balances[name] for name in order}) == expected
