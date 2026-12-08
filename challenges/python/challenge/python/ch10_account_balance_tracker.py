from datetime import date
from decimal import Decimal, InvalidOperation


class UnknownTransactionTypeError(Exception):
    """Raised when a transaction type is not 'deposit' or 'withdrawal'."""


class InvalidTransactionError(Exception):
    """Raised when a date, amount or required field is missing or bad."""


def track_balance(transactions, opening_balance=0):
    """Return (history, first_negative_date).

    history: list of dicts with date, type, amount and the balance after it.
    first_negative_date: the first date the balance was below zero, or None.
    """
    # 1. Check every row BEFORE calculating anything.
    cleaned = []
    for row_number, t in enumerate(transactions, start=1):
        for key in ("date", "type", "amount"):
            if key not in t:
                raise InvalidTransactionError(f"Row {row_number}: missing '{key}'.")

        kind = str(t["type"]).strip().lower()
        if kind not in ("deposit", "withdrawal"):
            raise UnknownTransactionTypeError(
                f"Row {row_number}: unknown type {t['type']!r} "
                f"(expected 'deposit' or 'withdrawal')."
            )

        try:
            amount = Decimal(str(t["amount"]))
        except InvalidOperation:
            raise InvalidTransactionError(
                f"Row {row_number}: amount {t['amount']!r} is not a number."
            )
        if not amount.is_finite() or amount <= 0:
            raise InvalidTransactionError(
                f"Row {row_number}: amount must be a positive number, got {t['amount']!r}."
            )

        try:
            when = date.fromisoformat(str(t["date"]))
        except ValueError:
            raise InvalidTransactionError(
                f"Row {row_number}: date {t['date']!r} is not in YYYY-MM-DD form."
            )

        cleaned.append({"date": when, "type": kind, "amount": amount})

    # 2. Oldest first. sort() keeps the original order for the same date.
    cleaned.sort(key=lambda row: row["date"])

    # 3. Running balance.
    balance = Decimal(str(opening_balance))
    first_negative = None
    history = []
    for row in cleaned:
        if row["type"] == "deposit":
            balance += row["amount"]
        else:
            balance -= row["amount"]
        history.append({**row, "balance": balance})
        if first_negative is None and balance < 0:
            first_negative = row["date"]

    return history, first_negative


def report(transactions):
    try:
        history, first_negative = track_balance(transactions)
    except (UnknownTransactionTypeError, InvalidTransactionError) as error:
        print(f"Could not calculate the balance: {error}\n")
        return

    for row in history:
        print(f"{row['date']}  {row['type']:<10} {row['amount']:>9.2f}  balance {row['balance']:>9.2f}")
    if first_negative is None:
        print("The balance never went below zero.\n")
    else:
        print(f"The balance first went below zero on {first_negative}.\n")


# ---------- Test data ----------
goes_negative = [
    {"date": "2024-01-01", "type": "deposit", "amount": 500},
    {"date": "2024-01-05", "type": "withdrawal", "amount": 200},
    {"date": "2024-01-09", "type": "withdrawal", "amount": 400},
    {"date": "2024-01-12", "type": "deposit", "amount": 250.50},
    {"date": "2024-01-15", "type": "withdrawal", "amount": 300},
]
never_negative = [
    {"date": "2024-02-01", "type": "deposit", "amount": 100},
    {"date": "2024-02-03", "type": "withdrawal", "amount": 100},   # exactly 0 is not below zero
    {"date": "2024-02-05", "type": "deposit", "amount": 50},
]
unknown_type = [
    {"date": "2024-03-01", "type": "deposit", "amount": 100},
    {"date": "2024-03-02", "type": "refund", "amount": 40},
]
bad_amount = [
    {"date": "2024-03-01", "type": "deposit", "amount": 100},
    {"date": "2024-03-02", "type": "withdrawal", "amount": -40},
]
messy_but_ok = [
    {"date": "2024-04-05", "type": " Withdrawal ", "amount": "30"},
    {"date": "2024-04-01", "type": "DEPOSIT", "amount": "0.10"},
    {"date": "2024-04-01", "type": "deposit", "amount": "0.20"},
]

for name, data in [("goes negative", goes_negative), ("never negative", never_negative),
                   ("unknown type", unknown_type), ("negative amount", bad_amount),
                   ("messy but valid (out of order)", messy_but_ok), ("empty list", [])]:
    print(f"--- {name} ---")
    report(data)

print(0.1 + 0.2, "<- plain floats")
print(Decimal("0.1") + Decimal("0.2"), "<- Decimal")