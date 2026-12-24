"""Day 24: remove duplicates from a sorted list, in place.

Two pointers: `write` is the end of the deduped prefix.
A value is kept only when it differs from the last kept one.
"""


def remove_duplicates(nums):
    """Dedupe a sorted list in place; return the new length."""
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def main() -> None:
    for nums in ([1, 1, 2], [0, 0, 1, 1, 1, 2, 2, 3, 3, 4], []):
        data = list(nums)
        k = remove_duplicates(data)
        print(f"{nums} -> length {k}, {data[:k]}")


if __name__ == "__main__":
    main()


# Self-tests
data = [1, 1, 2]
assert remove_duplicates(data) == 2 and data[:2] == [1, 2]
data = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
assert remove_duplicates(data) == 5 and data[:5] == [0, 1, 2, 3, 4]
assert remove_duplicates([]) == 0
assert remove_duplicates([7]) == 1
