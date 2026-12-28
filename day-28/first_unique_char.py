"""Day 28: first unique character.

Count every character first, then scan again and return the
index of the first one whose count is exactly one.
"""

from collections import Counter


def first_unique_char(s):
    """Return the index of the first non-repeating char, or -1."""
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


def main() -> None:
    for s in ("leetcode", "loveleetcode", "aabb"):
        print(f"{s!r} -> {first_unique_char(s)}")


if __name__ == "__main__":
    main()


# Self-tests
assert first_unique_char("leetcode") == 0
assert first_unique_char("loveleetcode") == 2
assert first_unique_char("aabb") == -1
assert first_unique_char("") == -1
assert first_unique_char("z") == 0
