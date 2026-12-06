"""Day 6: merge sort.

Sort a list with merge sort: split the list in half, sort each half,
then merge the two sorted halves back together.
"""


def merge_sort(items: list) -> list:
    """Return a new list with the elements of *items* in ascending order."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    for case in [[5, 2, 9, 1, 7], [3, 3, 1, 2], [], [42]]:
        print(f"{case} -> {merge_sort(case)}")


if __name__ == "__main__":
    main()


# Self-tests
assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert merge_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
assert merge_sort([]) == []
assert merge_sort([42]) == [42]
assert merge_sort([2, 1]) == [1, 2]
assert merge_sort([1, 2, 3]) == [1, 2, 3]
assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert merge_sort([-1, 3, 0, -2]) == [-2, -1, 0, 3]
