"""Day 14: bubble sort.

Sort a list of numbers in ascending order by repeatedly
stepping through the list, comparing adjacent pairs and
swapping them when they are in the wrong order. After each
pass the largest unsorted element has "bubbled up" to its
final position, so the next pass can stop one element
earlier. Stop early when a full pass makes no swaps.
"""


def bubble_sort(nums):
    """Return a new list with the numbers sorted ascending."""
    result = list(nums)
    n = len(result)
    for end in range(n, 1, -1):
        swapped = False
        for i in range(end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    for nums in ([5, 2, 9, 1, 7], [3, 1, 2], [1, 2, 3]):
        print(f"{nums} -> {bubble_sort(nums)}")


if __name__ == "__main__":
    main()


# Self-tests
assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert bubble_sort([3, 1, 2]) == [1, 2, 3]
assert bubble_sort([]) == []
assert bubble_sort([1]) == [1]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
assert bubble_sort([3, 2, 1]) == [1, 2, 3]
assert bubble_sort([4, 4, 1, 4]) == [1, 4, 4, 4]
assert bubble_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
