"""Day 8: two sum (两数之和).

Given a list of integers and a target, return the indices of the two
numbers that add up to the target. Each input has exactly one solution,
and the same element may not be used twice.

Approach: one pass with a hash map. For each number, check whether its
complement (target - number) has been seen before; if yes, return the
pair of indices. Otherwise store the number and its index.
"""


def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([1, 2, 3], 7) is None
    print("All tests passed.")
