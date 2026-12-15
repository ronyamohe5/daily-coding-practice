"""Day 15: reverse string.

Return a new string with the characters of the input in
reverse order, using a simple two-pointer swap on a list
of characters. The original string is left unchanged.
"""


def reverse_string(s):
    """Return a new string with the characters of s reversed."""
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


def main() -> None:
    for s in ("hello", "racecar", "Python"):
        print(f"{s!r} -> {reverse_string(s)!r}")


if __name__ == "__main__":
    main()


# Self-tests
assert reverse_string("hello") == "olleh"
assert reverse_string("racecar") == "racecar"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("ab") == "ba"
assert reverse_string("Python") == "nohtyP"
assert reverse_string("hello world") == "dlrow olleh"
assert reverse_string("12345") == "54321"
