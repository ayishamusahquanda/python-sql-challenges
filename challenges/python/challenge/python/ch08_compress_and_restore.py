import itertools


# ---------- Encode: "aaabccdddd" -> "a3b1c2d4" ----------
def encode(text):
    if text == "":
        return ""
    result = ""
    current = text[0]
    count = 1
    for char in text[1:]:
        if char == current:
            count += 1                      # same character: keep counting
        else:
            result += f"{current}{count}"   # character changed: save the finished group
            current = char
            count = 1
    result += f"{current}{count}"           # the last group never gets "saved" by the loop
    return result


# ---------- Decode: "a3b1c2d4" -> "aaabccdddd" ----------
def decode(encoded):
    result = ""
    i = 0
    while i < len(encoded):
        char = encoded[i]                   # the character
        i += 1
        digits = ""
        while i < len(encoded) and encoded[i].isdigit():   # the count can be 2+ digits
            digits += encoded[i]
            i += 1
        result += char * int(digits)
    return result


# ---------- Basic tests ----------
assert encode("aaabccdddd") == "a3b1c2d4"
assert decode("a3b1c2d4") == "aaabccdddd"
assert encode("") == "" and decode("") == ""
assert decode(encode("a" * 12 + "b")) == "a" * 12 + "b"    # a count of 12 needs 2 digits
print("Basic tests passed\n")

# ---------- Digits in the input ----------
print("Round trip on inputs WITH digits:")
for original in ["a1", "aa11", "112", "1", "1a1", "x99"]:
    encoded = encode(original)
    decoded = decode(encoded)
    shown = decoded if len(decoded) <= 30 else decoded[:30] + "..."
    print(f"{original!r:8} -> {encoded!r:12} -> {shown!r:36} {'OK' if decoded == original else 'BROKEN'}")


# ---------- Bulk test: every string up to length 6 ----------
def bulk(alphabet):
    total = bad = 0
    first_bad = None
    for length in range(1, 7):
        for combo in itertools.product(alphabet, repeat=length):
            s = "".join(combo)
            total += 1
            if decode(encode(s)) != s:
                bad += 1
                if first_bad is None:
                    first_bad = s
    return total, bad, first_bad

print("\n(total, broken, first broken input)")
print("letters only 'abc':      ", bulk("abc"))
print("letters + digits 'ab12': ", bulk("ab12"))