"""Day 9: word count.

Count how often each word appears in a piece of text, ignoring case
and punctuation, using a dictionary. Return the counts sorted by
frequency (most common first).
"""


import re
from collections import Counter


def word_count(text: str) -> dict:
    """Return a dict mapping each word in *text* to its count."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def most_common(text: str, n: int = 3) -> list:
    """Return the *n* most common words as (word, count) pairs."""
    counts = Counter(re.findall(r"[a-z0-9]+", text.lower()))
    return counts.most_common(n)


def main() -> None:
    text = "The cat sat on the mat. The cat was happy, and the mat was warm."
    print(word_count(text))
    print(most_common(text, 3))


if __name__ == "__main__":
    main()


# Self-tests
assert word_count("") == {}
assert word_count("hello") == {"hello": 1}
assert word_count("Hello hello HELLO") == {"hello": 3}
assert word_count("cat dog cat") == {"cat": 2, "dog": 1}
assert word_count("one, two; one!") == {"one": 2, "two": 1}
assert most_common("a b a c a b", 1) == [("a", 3)]
assert most_common("a b a c a b", 2) == [("a", 3), ("b", 2)]
assert most_common("", 3) == []
