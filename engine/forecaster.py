from dataclasses import dataclass


@dataclass(frozen=True)
class CashFlowEntry:
    label: str
    amount: float
    kind: str  # 'expense' or 'income'


@dataclass(frozen=True)
class ForecastSummary:
    current_balance: float
    total_expenses: float
    total_income: float
    daily_burn_rate: float
    days_until_zero: float | None
    projected_balance: float
    horizon_days: int


def forecast_cash_flow(
    starting_balance: float,
    entries: list[CashFlowEntry],
    elapsed_days: float,
    horizon_days: int = 30,
) -> ForecastSummary:
    if elapsed_days <= 0:
        raise ValueError('elapsed_days must be greater than 0')
    if horizon_days < 0:
        raise ValueError('horizon_days cannot be negative')

    total_expenses = 0.0
    total_income = 0.0
    for entry in entries:
        if entry.amount < 0:
            raise ValueError('Entry amount cannot be negative')
        if entry.kind == 'expense':
            total_expenses += entry.amount
        elif entry.kind == 'income':
            total_income += entry.amount
        else:
            raise ValueError(f'Unknown entry kind: {entry.kind!r}')

    current_balance = round(starting_balance - total_expenses + total_income, 2)
    net_outflow = total_expenses - total_income
    daily_burn_rate = round(net_outflow / elapsed_days, 4)

    if daily_burn_rate > 0 and current_balance > 0:
        days_until_zero: float | None = round(current_balance / daily_burn_rate, 1)
    else:
        days_until_zero = None

    projected_balance = round(current_balance - (daily_burn_rate * horizon_days), 2)

    return ForecastSummary(
        current_balance=current_balance,
        total_expenses=round(total_expenses, 2),
        total_income=round(total_income, 2),
        daily_burn_rate=daily_burn_rate,
        days_until_zero=days_until_zero,
        projected_balance=projected_balance,
        horizon_days=horizon_days,
    )
