from engine.forecaster import CashFlowEntry, forecast_cash_flow
from engine.splitter import Expense, calculate_balances, settle_debts


def run_demo() -> None:
    members = ['Nyasha', 'Alex', 'Sam']
    expenses = [
        Expense('Groceries & Household', 900.0, 'Nyasha', members),
        Expense('Internet & Utilities', 450.0, 'Alex', members),
        Expense('Transport', 300.0, 'Sam', ['Nyasha', 'Sam']),
    ]
    balances = calculate_balances(expenses, members)
    transfers = settle_debts(balances)

    print('=== Shared Expense Balances ===')
    for person, bal in balances.items():
        print(f'  {person}: {bal:+.2f}')

    print('\n=== Suggested Settlements ===')
    for t in transfers:
        print(f'  {t.from_person} -> {t.to_person}: {t.amount:.2f}')

    cash_entries = [
        CashFlowEntry('Groceries', 650.0, 'expense'),
        CashFlowEntry('Commute', 250.0, 'expense'),
        CashFlowEntry('Stipend / Side Income', 1200.0, 'income'),
    ]
    forecast = forecast_cash_flow(starting_balance=2500.0, entries=cash_entries, elapsed_days=10.0, horizon_days=20)
    print('\n=== Cash-Flow Forecast ===')
    print(f'  Current Balance: {forecast.current_balance:.2f}')
    print(f'  Daily Net Burn Rate: {forecast.daily_burn_rate:.2f}/day')
    print(f'  Days Until Zero: {forecast.days_until_zero if forecast.days_until_zero is not None else "N/A (net positive / non-burning)"}')
    print(f'  Projected Balance ({forecast.horizon_days}d): {forecast.projected_balance:.2f}')


if __name__ == '__main__':
    run_demo()
