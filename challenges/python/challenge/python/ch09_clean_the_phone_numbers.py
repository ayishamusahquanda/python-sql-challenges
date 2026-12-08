DIGITS = "0123456789"
ALLOWED_EXTRAS = " -()."      # separators people type between digits


def check_phone(raw):
    """Return (standard_number, None) if valid, or (None, reason) if rejected."""
    text = "" if raw is None else str(raw).strip()

    # 1. Only digits, separators, and a "+" at the very start are allowed.
    body = text[1:] if text.startswith("+") else text
    for ch in body:
        if ch not in DIGITS + ALLOWED_EXTRAS:
            return None, f"contains an invalid character: {ch!r}"

    # 2. Keep only the digits.
    digits = "".join(ch for ch in text if ch in DIGITS)
    if digits == "":
        return None, "empty or contains no digits"

    # 3. International numbers that are not Ghana's.
    if text.startswith("+") and not digits.startswith("233"):
        return None, "international number but not +233 (not Ghana)"
    if digits.startswith("00") and not digits.startswith("00233"):
        return None, "international prefix 00 but not 233 (not Ghana)"

    # 4. Work out the 9-digit national number from each accepted layout.
    if len(digits) == 12 and digits.startswith("233"):
        national = digits[3:]                 # 233 + 9 digits
    elif len(digits) == 14 and digits.startswith("00233"):
        national = digits[5:]                 # 00233 + 9 digits
    elif len(digits) == 10 and digits.startswith("0"):
        national = digits[1:]                 # 0 + 9 digits
    elif len(digits) == 9 and not digits.startswith("0"):
        national = digits                     # leading 0 was lost (e.g. by Excel)
    else:
        if digits.startswith("233"):
            return None, f"starts with 233 but has {len(digits)} digits; expected 12"
        if digits.startswith("0"):
            return None, f"starts with 0 but has {len(digits)} digits; expected 10"
        if len(digits) < 9:
            return None, f"too short: {len(digits)} digits; expected 9 after the leading 0"
        return None, f"too long or unrecognised layout: {len(digits)} digits"

    # 5. The 9 digits must not start with 0.
    if national.startswith("0"):
        return None, "the digits after the country code or leading 0 start with another 0"

    return "+233" + national, None


def clean_phone(raw):
    """The function the brief asks for: standard number, or None."""
    number, reason = check_phone(raw)
    return number


# ---------- Tests from the brief ----------
assert clean_phone("0241234567") == "+233241234567"
assert clean_phone("024 123 4567") == "+233241234567"
assert clean_phone("+233-24-123-4567") == "+233241234567"
assert clean_phone("233241234567") == "+233241234567"
assert clean_phone("24123456") is None
print("Brief examples passed\n")

# ---------- Extra messy numbers ----------
messy = [
    "0241234567", "024 123 4567", "+233-24-123-4567", "233241234567", "24123456",
    "241234567", "(024) 123-4567", "00233241234567", " 0241234567 ",
    "+44 7911 123456", "024-123-456", "02412345678", "0241234567x",
    "+233 24 123 456", "", None, "---", "0001234567", "+233+24123456",
]

cleaned, rejected = [], []
for raw in messy:
    number, reason = check_phone(raw)
    if number is None:
        rejected.append((raw, reason))
    else:
        cleaned.append((raw, number))

print(f"ACCEPTED ({len(cleaned)}):")
for raw, number in cleaned:
    print(f"  {raw!r:22} -> {number}")

print(f"\nREJECTED ({len(rejected)}):")
for raw, reason in rejected:
    print(f"  {raw!r:22} -> {reason}")


    