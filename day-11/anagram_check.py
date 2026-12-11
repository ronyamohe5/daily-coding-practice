"""Day 11: anagram check.

Check whether two strings are anagrams of each other: they must
contain exactly the same letters with the same counts, ignoring case
and spaces.
"""


def is_anagram(first: str, second: str) -> bool:
    """Return True if *first* and *second* are anagrams."""
    def letters(text: str) -> list:
        return sorted(ch for ch in text.lower() if ch.isalpha())

    return letters(first) == letters(second)


def main() -> None:
    pairs = [
        ("listen", "silent"),
        ("dormitory", "dirty room"),
        ("hello", "world"),
        ("Astronomer", "Moon starer"),
        ("", ""),
    ]
    for a, b in pairs:
        print(f"{a!r} vs {b!r}: {is_anagram(a, b)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_anagram("listen", "silent") is True
assert is_anagram("dormitory", "dirty room") is True
assert is_anagram("Astronomer", "Moon starer") is True
assert is_anagram("hello", "world") is False
assert is_anagram("apple", "papel") is True
assert is_anagram("apple", "appelx") is False
assert is_anagram("", "") is True
assert is_anagram("a", "") is False
