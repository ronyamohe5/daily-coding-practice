"""Day 26: climbing stairs.

Each step climbs 1 or 2 stairs, so ways(n) = ways(n-1) + ways(n-2).
Keep only the last two values instead of a whole table.
"""


def climb_stairs(n):
    """Return the number of distinct ways to climb n stairs."""
    if n <= 2:
        return n
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr


def main() -> None:
    for n in (1, 2, 3, 5, 10):
        print(f"n={n} -> {climb_stairs(n)}")


if __name__ == "__main__":
    main()


# Self-tests
assert climb_stairs(1) == 1
assert climb_stairs(2) == 2
assert climb_stairs(3) == 3
assert climb_stairs(5) == 8
assert climb_stairs(10) == 89
