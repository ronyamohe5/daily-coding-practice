"""Day 25: roman numeral to integer.

Scan left to right: if a symbol is worth less than the next
one (IV, IX, XL...), subtract it; otherwise add it.
"""


VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    """Convert a roman numeral string to its integer value."""
    total = 0
    for i, ch in enumerate(s):
        value = VALUES[ch]
        if i + 1 < len(s) and value < VALUES[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


def main() -> None:
    for s in ("III", "IV", "IX", "LVIII", "MCMXCIV"):
        print(f"{s} -> {roman_to_int(s)}")


if __name__ == "__main__":
    main()


# Self-tests
assert roman_to_int("III") == 3
assert roman_to_int("IV") == 4
assert roman_to_int("IX") == 9
assert roman_to_int("LVIII") == 58
assert roman_to_int("MCMXCIV") == 1994
