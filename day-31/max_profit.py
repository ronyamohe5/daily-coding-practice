"""Day 31: best time to buy and sell stock.

Track the lowest price seen so far; at each day the best
profit from selling today is price minus that minimum.
One pass, no need to compare every pair.
"""


def max_profit(prices):
    """Return the maximum profit from one buy and one later sell."""
    lowest = float("inf")
    best = 0
    for price in prices:
        lowest = min(lowest, price)
        best = max(best, price - lowest)
    return best


def main() -> None:
    for prices in ([7, 1, 5, 3, 6, 4], [7, 6, 4, 3, 1], [2, 4, 1]):
        print(f"{prices} -> {max_profit(prices)}")


if __name__ == "__main__":
    main()


# Self-tests
assert max_profit([7, 1, 5, 3, 6, 4]) == 5
assert max_profit([7, 6, 4, 3, 1]) == 0
assert max_profit([2, 4, 1]) == 2
assert max_profit([]) == 0
assert max_profit([5]) == 0
