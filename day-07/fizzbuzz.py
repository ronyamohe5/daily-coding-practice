"""Day 7: fizzbuzz.

For each number from 1 to n: return "Fizz" if it is divisible by 3,
"Buzz" if divisible by 5, "FizzBuzz" if divisible by both,
otherwise the number itself as a string.
"""


def fizzbuzz(n: int) -> list:
    """Return the FizzBuzz sequence from 1 to *n* as a list of strings."""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def main() -> None:
    for item in fizzbuzz(15):
        print(item)


if __name__ == "__main__":
    main()


# Self-tests
assert fizzbuzz(1) == ["1"]
assert fizzbuzz(3) == ["1", "2", "Fizz"]
assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizzbuzz(15)[14] == "FizzBuzz"
assert fizzbuzz(15) == [
    "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
    "11", "Fizz", "13", "14", "FizzBuzz",
]
assert fizzbuzz(0) == []
assert fizzbuzz(30)[29] == "FizzBuzz"
assert fizzbuzz(30)[2] == "Fizz"
