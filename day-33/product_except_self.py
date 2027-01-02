"""Day 33: product of array except self.

Two passes without division: first store in each slot the
product of everything to its left, then sweep from the
right multiplying by the product of everything to its right.
"""


def product_except_self(nums):
    """Return a list where each entry is the product of all others."""
    result = [1] * len(nums)
    left = 1
    for i, num in enumerate(nums):
        result[i] = left
        left *= num
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result


def main() -> None:
    for nums in ([1, 2, 3, 4], [-1, 1, 0, -3, 3]):
        print(f"{nums} -> {product_except_self(nums)}")


if __name__ == "__main__":
    main()


# Self-tests
assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
assert product_except_self([2, 3]) == [3, 2]
