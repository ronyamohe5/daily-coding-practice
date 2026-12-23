"""Day 23: longest common prefix of a list of strings.

Start with the first string as the candidate and shrink it
from the end until every other string starts with it.
"""


def longest_common_prefix(strs):
    """Return the longest prefix shared by all strings."""
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def main() -> None:
    for strs in (["flower", "flow", "flight"], ["dog", "racecar", "car"], ["alone"]):
        print(f"{strs} -> {longest_common_prefix(strs)!r}")


if __name__ == "__main__":
    main()


# Self-tests
assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
assert longest_common_prefix(["dog", "racecar", "car"]) == ""
assert longest_common_prefix(["alone"]) == "alone"
assert longest_common_prefix([]) == ""
assert longest_common_prefix(["abc", "abc", "abc"]) == "abc"
