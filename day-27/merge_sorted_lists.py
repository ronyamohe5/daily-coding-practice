"""Day 27: merge two sorted lists.

Walk both lists with two pointers, always taking the smaller
front element; append whatever remains at the end.
"""


def merge_sorted(a, b):
    """Merge two sorted lists into one sorted list."""
    merged, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i]); i += 1
        else:
            merged.append(b[j]); j += 1
    return merged + a[i:] + b[j:]


def main() -> None:
    for a, b in (([1, 3, 5], [2, 4, 6]), ([], [1]), ([1, 2], [])):
        print(f"{a} + {b} -> {merge_sorted(a, b)}")


if __name__ == "__main__":
    main()


# Self-tests
assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([], [1]) == [1]
assert merge_sorted([1, 2], []) == [1, 2]
assert merge_sorted([1, 1], [1]) == [1, 1, 1]
assert merge_sorted([-3, 0], [-1, 2]) == [-3, -1, 0, 2]
