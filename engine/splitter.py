from dataclasses import dataclass


@dataclass(frozen=True)
class Expense:
    description: str
    amount: float
    paid_by: str
    participants: list[str]
    weights: dict[str, float] | None = None


@dataclass(frozen=True)
class Transfer:
    from_person: str
    to_person: str
    amount: float


def calculate_balances(expenses: list[Expense], members: list[str]) -> dict[str, float]:
    if not members:
        raise ValueError('At least one member is required')
    balances: dict[str, float] = {m: 0.0 for m in members}

    for exp in expenses:
        if exp.amount < 0:
            raise ValueError('Expense amount cannot be negative')
        if exp.paid_by not in balances:
            raise ValueError(f'Payer {exp.paid_by!r} is not in members')
        if not exp.participants:
            raise ValueError('Expense must have at least one participant')
        for person in exp.participants:
            if person not in balances:
                raise ValueError(f'Participant {person!r} is not in members')

        balances[exp.paid_by] += exp.amount

        if exp.weights is None:
            share = exp.amount / len(exp.participants)
            for person in exp.participants:
                balances[person] -= share
        else:
            total_weight = sum(exp.weights.get(p, 0.0) for p in exp.participants)
            if total_weight <= 0:
                raise ValueError('Total weight for participants must be positive')
            for person in exp.participants:
                w = exp.weights.get(person, 0.0)
                balances[person] -= exp.amount * (w / total_weight)

    return {k: round(v, 2) for k, v in balances.items()}


class _PersonAmount:
    def __init__(self, name: str, amount: float) -> None:
        self.name = name
        self.amount = amount


def settle_debts(balances: dict[str, float]) -> list[Transfer]:
    debtors = [_PersonAmount(name, -bal) for name, bal in balances.items() if round(bal, 2) < -0.005]
    creditors = [_PersonAmount(name, bal) for name, bal in balances.items() if round(bal, 2) > 0.005]

    transfers: list[Transfer] = []
    i, j = 0, 0
    while i < len(debtors) and j < len(creditors):
        debtor = debtors[i]
        creditor = creditors[j]
        payment = round(min(debtor.amount, creditor.amount), 2)
        if payment > 0:
            transfers.append(Transfer(from_person=debtor.name, to_person=creditor.name, amount=payment))
        debtor.amount = round(debtor.amount - payment, 2)
        creditor.amount = round(creditor.amount - payment, 2)
        if debtor.amount <= 0.005:
            i += 1
        if creditor.amount <= 0.005:
            j += 1

    return transfers
