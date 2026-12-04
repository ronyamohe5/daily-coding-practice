"""Day 4: binary search.

Search a sorted list for a target value in O(log n) time, returning the
index of the target or -1 when it is absent.
"""


def binary_search(items: list, target) -> int:
    """Return the index of *target* in sorted *items*, or -1 if absent."""
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 7, 100]:
        print(f"{target}: {binary_search(numbers, target)}")


if __name__ == "__main__":
    main()


# Self-tests
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 2) == 0
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91) == 9
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 7) == -1
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 100) == -1
assert binary_search([], 1) == -1
assert binary_search([42], 42) == 0
assert binary_search([42], 7) == -1
