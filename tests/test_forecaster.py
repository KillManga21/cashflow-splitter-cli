import pytest
from engine.forecaster import CashFlowEntry, forecast_cash_flow


def test_burn_rate_and_days_until_zero():
    entries = [
        CashFlowEntry('Groceries', 600.0, 'expense'),
        CashFlowEntry('Transport', 400.0, 'expense'),
    ]
    summary = forecast_cash_flow(starting_balance=3000.0, entries=entries, elapsed_days=10.0, horizon_days=15)
    assert summary.current_balance == 2000.0
    assert summary.daily_burn_rate == 100.0
    assert summary.days_until_zero == 20.0
    assert summary.projected_balance == 500.0


def test_net_positive_cashflow_has_no_zero_runway():
    entries = [
        CashFlowEntry('Food', 300.0, 'expense'),
        CashFlowEntry('Freelance', 800.0, 'income'),
    ]
    summary = forecast_cash_flow(starting_balance=1000.0, entries=entries, elapsed_days=10.0, horizon_days=10)
    assert summary.current_balance == 1500.0
    assert summary.daily_burn_rate == -50.0
    assert summary.days_until_zero is None
    assert summary.projected_balance == 2000.0


def test_invalid_elapsed_days_raises():
    with pytest.raises(ValueError):
        forecast_cash_flow(1000.0, [], elapsed_days=0.0)
