# Cashflow Splitter CLI

A command-line tool for splitting shared expenses fairly among groups and forecasting personal cash-flow burn rate and runway.

## Modules
- `engine/splitter.py`: Computes net balances (equal or weighted shares) and settles group debts with minimal transfers.
- `engine/forecaster.py`: Calculates daily net burn rate, estimated days until zero, and future balance projections.
- `main.py`: Runs an end-to-end sample report across group splitting and personal cash flow.
- `tests/`: Automated `pytest` suite covering splitting and forecasting edge cases.

## Setup & Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install pytest
python -m pytest -v
python main.py
```
