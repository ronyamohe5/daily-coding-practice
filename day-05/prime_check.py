"""Day 5: prime check.

Check whether an integer is prime: a prime is greater than 1 and has
no divisors other than 1 and itself.
"""


def is_prime(n: int) -> bool:
    """Return True if *n* is prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def main() -> None:
    for n in [2, 3, 4, 17, 25, 97, 100]:
        print(f"{n}: {is_prime(n)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(17) is True
assert is_prime(97) is True
assert is_prime(1) is False
assert is_prime(0) is False
assert is_prime(-5) is False
assert is_prime(4) is False
assert is_prime(25) is False
assert is_prime(100) is False
