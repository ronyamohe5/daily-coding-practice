"""Day 29: longest substring without repeating characters.

Sliding window: move the right edge one char at a time and
jump the left edge past any repeat inside the window.
"""


def longest_substring(s):
    """Return the length of the longest repeat-free substring."""
    last_seen, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def main() -> None:
    for s in ("abcabcbb", "bbbbb", "pwwkew"):
        print(f"{s!r} -> {longest_substring(s)}")


if __name__ == "__main__":
    main()


# Self-tests
assert longest_substring("abcabcbb") == 3
assert longest_substring("bbbbb") == 1
assert longest_substring("pwwkew") == 3
assert longest_substring("") == 0
assert longest_substring("au") == 2
