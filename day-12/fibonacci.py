"""Day 12: fibonacci.

Return the first n Fibonacci numbers, starting from 0, 1:
each later number is the sum of the two before it.
"""


def fibonacci(n: int) -> list:
    """Return a list of the first *n* Fibonacci numbers."""
    if n <= 0:
        return []
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def main() -> None:
    for n in [1, 2, 5, 10]:
        print(f"fibonacci({n}) = {fibonacci(n)}")


if __name__ == "__main__":
    main()


# Self-tests
assert fibonacci(0) == []
assert fibonacci(1) == [0]
assert fibonacci(2) == [0, 1]
assert fibonacci(5) == [0, 1, 1, 2, 3]
assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
assert fibonacci(7)[-1] == 8
