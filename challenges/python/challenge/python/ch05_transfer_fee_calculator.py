import math

def calc_fee(amount):
    if isinstance(amount, bool) or not isinstance (amount, (int,float)):
        raise TypeError("Amount must be a number, got " + type(amount).__name__ + ".")
    if not math.isfinite(amount):
        raise ValueError("Amount must be a finite number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount <= 100:
        return 1.00
    elif amount <= 500:
        return round(amount * 0.015, 2)
    else:
        return 10.00


assert calc_fee(100) == 1
assert calc_fee(100.01) == 1.5
assert calc_fee(500) == 7.5
assert calc_fee(500.01) == 10
print("All boundary tests passed.")


for bad in [0, -5, "abc", None, True]:
    try:
        calc_fee(bad)
        print("FAIL: no error for", repr (bad))
    except (TypeError, ValueError) as error:
        print("OK:", repr(bad), "->", error)