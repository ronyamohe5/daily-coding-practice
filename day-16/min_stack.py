"""Day 16: min stack.

A stack that can also report its smallest element in O(1).
Each entry stores the value together with the minimum of the
stack up to that point, so popping restores the previous min.
"""


class MinStack:
    """Stack with push, pop, top and get_min, all O(1)."""

    def __init__(self):
        self._items = []  # list of (value, min_so_far)

    def push(self, value):
        current_min = value if not self._items else min(value, self._items[-1][1])
        self._items.append((value, current_min))

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty MinStack")
        return self._items.pop()[0]

    def top(self):
        if not self._items:
            raise IndexError("top of empty MinStack")
        return self._items[-1][0]

    def get_min(self):
        if not self._items:
            raise IndexError("get_min of empty MinStack")
        return self._items[-1][1]


def main() -> None:
    stack = MinStack()
    for value in (5, 3, 7, 3, 9):
        stack.push(value)
        print(f"push {value}: top={stack.top()}, min={stack.get_min()}")
    while True:
        try:
            print(f"pop {stack.pop()}", end="")
            print(f": min now {stack.get_min()}")
        except IndexError:
            print(" (stack empty)")
            break


if __name__ == "__main__":
    main()


# Self-tests
_s = MinStack()
_s.push(5)
assert _s.get_min() == 5
_s.push(3)
assert _s.top() == 3 and _s.get_min() == 3
_s.push(7)
assert _s.get_min() == 3
assert _s.pop() == 7
assert _s.pop() == 3
assert _s.get_min() == 5
_s.push(2)
_s.push(2)
assert _s.pop() == 2 and _s.get_min() == 2
