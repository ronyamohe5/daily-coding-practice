"""Day 10: balanced parentheses.

Check whether a string of brackets is balanced, using a stack:
every closing bracket must match the most recent unmatched opening
bracket, and nothing may be left unmatched at the end.
"""


def is_balanced(text: str) -> bool:
    """Return True if the brackets in *text* are balanced."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


def main() -> None:
    samples = ["()", "([])", "{[()]}", "([)]", "((()", "", "a(b[c]d)e"]
    for s in samples:
        print(f"{s!r}: {is_balanced(s)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_balanced("()") is True
assert is_balanced("([])") is True
assert is_balanced("{[()]}") is True
assert is_balanced("([)]") is False
assert is_balanced("((()") is False
assert is_balanced("") is True
assert is_balanced("a(b[c]d)e") is True
assert is_balanced(")") is False
