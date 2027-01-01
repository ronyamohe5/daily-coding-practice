"""Day 32: majority element (Boyer-Moore voting).

Keep a candidate and a counter: a matching value votes
for the candidate, a different value cancels one vote.
A true majority (more than half) can never be cancelled out.
"""


def majority_element(nums):
    """Return the value occurring more than len(nums) // 2 times."""
    candidate = None
    votes = 0
    for num in nums:
        if votes == 0:
            candidate, votes = num, 1
        elif num == candidate:
            votes += 1
        else:
            votes -= 1
    return candidate


def main() -> None:
    for nums in ([3, 2, 3], [2, 2, 1, 1, 1, 2, 2], [1]):
        print(f"{nums} -> {majority_element(nums)}")


if __name__ == "__main__":
    main()


# Self-tests
assert majority_element([3, 2, 3]) == 3
assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
assert majority_element([1]) == 1
assert majority_element([6, 5, 5]) == 5
