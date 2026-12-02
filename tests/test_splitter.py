import pytest
from engine.splitter import Expense, Transfer, calculate_balances, settle_debts


def test_equal_split_and_settlement():
    members = ['Alex', 'Sam', 'Jordan']
    expenses = [
        Expense(description='Groceries', amount=300.0, paid_by='Alex', participants=members),
        Expense(description='Internet', amount=150.0, paid_by='Sam', participants=members),
    ]
    balances = calculate_balances(expenses, members)
    assert balances == {'Alex': 150.0, 'Sam': 0.0, 'Jordan': -150.0}

    transfers = settle_debts(balances)
    assert transfers == [Transfer(from_person='Jordan', to_person='Alex', amount=150.0)]


def test_weighted_split():
    members = ['Alex', 'Sam']
    expenses = [
        Expense(
            description='Rent',
            amount=1000.0,
            paid_by='Alex',
            participants=members,
            weights={'Alex': 0.6, 'Sam': 0.4},
        )
    ]
    balances = calculate_balances(expenses, members)
    assert balances == {'Alex': 400.0, 'Sam': -400.0}
    assert settle_debts(balances) == [Transfer(from_person='Sam', to_person='Alex', amount=400.0)]


def test_negative_expense_raises():
    with pytest.raises(ValueError):
        calculate_balances([Expense('Bad', -10.0, 'Alex', ['Alex'])], ['Alex'])
