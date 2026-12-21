"""Day 21: coin change (fewest coins).

Dynamic programming: dp[a] = fewest coins to make amount a.
Build up from 0; each coin can extend a smaller amount by one.
"""


def coin_change(coins, amount):
    """Return the fewest coins summing to amount, or -1 if impossible."""
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


def main() -> None:
    for coins, amount in (([1, 2, 5], 11), ([2], 3), ([1], 0), ([1, 3, 4], 6)):
        print(f"coins={coins}, amount={amount} -> {coin_change(coins, amount)}")


if __name__ == "__main__":
    main()


# Self-tests
assert coin_change([1, 2, 5], 11) == 3
assert coin_change([2], 3) == -1
assert coin_change([1], 0) == 0
assert coin_change([1, 3, 4], 6) == 2
assert coin_change([5, 10], 25) == 3
