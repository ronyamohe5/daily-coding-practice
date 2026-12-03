"""Day 3: palindrome check.

A palindrome reads the same forwards and backwards, ignoring case,
spaces and punctuation (e.g. "A man, a plan, a canal: Panama").
"""

import re


def is_palindrome(text: str) -> bool:
    """Return True if *text* is a palindrome (case/punctuation-insensitive)."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def main() -> None:
    samples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "hello",
        "Madam",
        "No 'x' in Nixon",
    ]
    for s in samples:
        print(f"{s!r}: {is_palindrome(s)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_palindrome("racecar") is True
assert is_palindrome("RaceCar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("No 'x' in Nixon") is True
assert is_palindrome("hello") is False
assert is_palindrome("") is True
assert is_palindrome("a") is True
