"""Day 13: gcd.

Return the greatest common divisor of two integers,
using the Euclidean algorithm: replace the larger number
by the remainder of dividing it by the smaller one,
and repeat until the remainder is zero.
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of *a* and *b*."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def main() -> None:
    for a, b in [(12, 18), (48, 36), (17, 5), (0, 7)]:
        print(f"gcd({a}, {b}) = {gcd(a, b)}")


if __name__ == "__main__":
    main()


# Self-tests
assert gcd(12, 18) == 6
assert gcd(48, 36) == 12
assert gcd(17, 5) == 1
assert gcd(0, 7) == 7
assert gcd(7, 0) == 7
assert gcd(-12, 18) == 6
assert gcd(100, 25) == 25
assert gcd(13, 13) == 13
