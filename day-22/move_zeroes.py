"""Day 22: move zeroes to the end, keeping order.

Two pointers: `write` marks where the next non-zero goes.
Swap each non-zero forward; zeroes collect at the back.
"""


def move_zeroes(nums):
    """Move zeroes to the end in place, preserving non-zero order."""
    write = 0
    for read, value in enumerate(nums):
        if value != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


def main() -> None:
    for nums in ([0, 1, 0, 3, 12], [0, 0, 1], [1, 2, 3]):
        print(f"{nums} -> {move_zeroes(list(nums))}")


if __name__ == "__main__":
    main()


# Self-tests
assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
assert move_zeroes([0, 0, 1]) == [1, 0, 0]
assert move_zeroes([1, 2, 3]) == [1, 2, 3]
assert move_zeroes([0, 0]) == [0, 0]
assert move_zeroes([]) == []
