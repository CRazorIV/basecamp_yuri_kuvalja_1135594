from collections.abc import Callable, Iterator
from functools import wraps

PEG_SOURCE = "A"
PEG_TARGET = "C"
PEG_SPARE = "B"


# # Higher order exercise 1: a function is an object, 'double' is just a second name for f
# def f(x):
#     return x * x
#
#
# double = f
# print(double(3), f(5))  # 9 25


# # Higher order exercise 2: functions can be stored in a list and called from there
# def square(x: int) -> int:
#     return x ** 2
#
#
# def cube(x: int) -> int:
#     return x ** 3
#
#
# funcs: list[Callable[[int], int]] = [square, cube]
# print(funcs[0](10), funcs[1](10))  # 100 1000
# for func in funcs:
#     print(func(5))  # 25, 125


# # Higher order exercise 3: sorted() takes a function as 'key' and sorts on its result
# NAMES: list[str] = ["Ann", "Benjamin", "Alexander", "Michael"]
# print(sorted(NAMES))  # alphabetical
# print(sorted(NAMES, key=len))  # shortest first, equal lengths keep their order (stable sort)
# print(sorted(NAMES, key=lambda x: x[1] if type(x) is str and len(x) > 2 else None))  # on the 2nd letter


# Higher order exercise 4 (generators): yield gives one value at a time, nothing is stored in a list
def power_n_range(first: int = 0, last: int = 1, n: int = 1) -> Iterator[int]:
    for x in range(first, last):
        yield x ** n


# Higher order exercise 5 (decorators): wrap a function with a check, without changing the function itself
def division_fixed(func: Callable[[float, float], float]) -> Callable[[float, float], float | None]:
    @wraps(func)
    def check_params(a: float, b: float) -> float | None:
        if b == 0:
            print(f"Cannot divide {a} by zero")
            return None
        return func(a, b)

    return check_params


@division_fixed
def division(a: float, b: float) -> float:
    return a / b


# Recursive exercise 1: Tower of Hanoi, move n - 1 disks out of the way, move the largest, put n - 1 back on top
def hanoi(disks: int, source: str, target: str, spare: str) -> list[tuple[str, str]]:
    if disks == 0:
        return []
    return (hanoi(disks - 1, source, spare, target)
            + [(source, target)]
            + hanoi(disks - 1, spare, target, source))


# Recursive exercise 2: m^n = m * m^(n - 1), the missing base case is m^0 = 1
def rec_power(m: int, n: int) -> int:
    '''
    The function implements m to the power of n, recursively.
    '''
    if n < 0:
        raise ValueError("n must be 0 or larger")
    if n == 0:
        return 1
    return m * rec_power(m, n - 1)


if __name__ == "__main__":
    for value in power_n_range(1, 6, 2):
        print(value, end=" ")  # 1 4 9 16 25
    print()
    print(list(power_n_range(0, 4, 3)))  # [0, 1, 8, 27]

    print(division(10, 2))  # 5.0
    print(division(10, 0))  # Cannot divide 10 by zero, then None

    for move_number, (source, target) in enumerate(hanoi(3, PEG_SOURCE, PEG_TARGET, PEG_SPARE), start=1):
        print(f"Move {move_number}: {source} -> {target}")

    print(rec_power(5, 3))  # 125
    print(rec_power(7, 0))  # 1
