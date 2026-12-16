# Python 15: Higher Order & Recursive Functions.

**Introduction**: This document presents learning steps for Python 15. In Python 15, you will learn and practice higher order & recursive functions in Python. Recursive functions are the functions that call themselves. In majority of cases, you may implement a solution, non-recursively. There are cases that the definition is naturally recursive. In these cases, recursive functions can be easier to implement.

**Note**: In this phase, it is expected the learner can plan and run required learning process towards the goals of the week: making solutions to the given problems and product(s).

## Materials:

The activities are designed based on these following references:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)

- Free research.


## Path:

### Step: Functions Are First-Class Citizens.

#### Goals:

```
After taking this step, you will be able to:
	1. understand programs using: functions as parameters, generators and decorators.
	2. understand recursive functions.
```

#### What to learn?

**Note:** If this is the first time that you try recursion, it is very cruccial to start with small steps, small examples, seeing more samples and trying yourself. It will take time to feel confident in writing a solution recursively. Be patient.

1. Using **BRef-01, Chapter 9 (Section: Recursion)** make a plan for the week to learn basics of recursive functions in Python.
	- Read proposed book chapter and practice basic steps.
	- Make an overview of the provided problems and final product.
	- Plan what you need to learn in order to provide your solutions.
	- Read proposed book chapter and practice basic provided examples.
	- Read [this resource](https://www.pythontutorial.net/python-basics/python-recursive-functions/) and run provided examples.
	- Watch [this video](https://www.youtube.com/watch?v=m1Fjdnj_Mds).

**Overview of the problems and final product:** week 15 has two parts. The first part shows that a function in Python is an object like any other: it can get a second name, be stored in a list, be passed to another function (`sorted(..., key=...)`), produce values one by one (generator) or be wrapped by another function (decorator). The second part is recursion: a function that calls itself on a smaller version of the same problem, until it reaches a base case it can answer directly. The final product is `week15/main.py` with a generator, a decorator that makes `division` safe, a recursive Tower of Hanoi solver and the fixed `rec_power`. Week 16 is the master assignment.

**Plan for the week:**

| Day | What | Result |
| :-- | :--- | :----- |
| 1 | Read this document and BRef-01 ch. 9 (functions as objects, inner functions, closures) | higher order exercises 1 - 3 |
| 2 | Generators (`yield`) and decorators, BRef-01 ch. 9 | higher order exercises 3 (generators) - 4 |
| 3 | BRef-01 ch. 9 (Recursion), the pythontutorial.net page and the video | small recursive examples (count down, sum of a list) |
| 4 | Play Tower of Hanoi, then write the recursive solution | recursive exercise 1, `hanoi()` |
| 5 | Fix `rec_power`, test everything | recursive exercise 2, `week15/main.py` |

**What I need to learn for that:** that a function name is only a reference to a function object (without `()` it is not called), what `key=` does in `sorted()`, the difference between `return` and `yield`, how an inner function plus `@decorator` replaces the original function, and for recursion: the *base case* (when to stop) and the *recursive step* (a call on a smaller problem that moves towards the base case).

**Small recursive examples I practised first:**

```python
def count_down(n: int) -> None:
    if n == 0:          # base case: stop
        print("Go!")
        return
    print(n)
    count_down(n - 1)   # recursive step: a smaller problem


def recursive_sum(numbers: list[int]) -> int:
    if not numbers:     # base case: the sum of an empty list is 0
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


count_down(3)                       # 3 2 1 Go!
print(recursive_sum([1, 2, 3, 4]))  # 10
```


<hr>

## Exercises Higher Order Function:

1. *Functions can be assigned to different variables*. Read the code given below and write down the result of the program:

```python
def f(x):
    return x*x
double = f
print(double(3) , f(5))

```

**Answer:** `9 25`. `double = f` (without `()`) does not call `f`, it gives the same function object a second name. `double(3)` therefore runs `f(3)` = `3 * 3` = `9` and `f(5)` = `25`. `print` with two arguments puts a space between them.
2. *Functions can be collected within a structure*. Read the code given below and write down the result of the program:
```python
def f(x):
    return x**2

def g(x):
    return x**3
funcs = [f, g]
#accessing elements of the list separately
print(funcs[0](10), funcs[1](10))
# iterating over functions
for i in funcs:
    print(i(5))
```

**Answer:**

```
100 1000
25
125
```

`funcs[0]` is `f` and `funcs[1]` is `g`, so `funcs[0](10)` = `10 ** 2` = `100` and `funcs[1](10)` = `10 ** 3` = `1000`. In the loop `i` is first `f` (`5 ** 2` = `25`) and then `g` (`5 ** 3` = `125`). A list of functions is useful when you want to apply several operations to the same value without an `if` for every operation.
3. *Functions as arguments to functions*. Read the code given below and write down the result of the program:

```python
names = ['Ann','Benjamin','Alexander','Michael']
print(sorted(names)) # what will be printed here? Why?
print(sorted(names,key=len)) # what will be printed here? Why?
print(sorted(names,key=lambda x: x[1] if type(x) is str and len(x)>2 else None)) # what will be printed here? Why?
```

**Answer:**

```
['Alexander', 'Ann', 'Benjamin', 'Michael']
['Ann', 'Michael', 'Benjamin', 'Alexander']
['Benjamin', 'Michael', 'Alexander', 'Ann']
```

1. Without `key` strings are compared character by character: `Al` < `An` < `B` < `M`.
2. `key=len` means `sorted` calls `len()` on every name and sorts on that number (`3, 7, 8, 9`). The function is passed *without* `()`: `sorted` calls it itself, that is what makes `sorted` a higher order function. When two keys are equal the original order is kept (Python's sort is *stable*).
3. The lambda returns the second letter of every name: `n`, `e`, `l`, `i`. Sorted on that: `e` (Benjamin), `i` (Michael), `l` (Alexander), `n` (Ann). Careful: for a string of 2 characters or less the lambda returns `None`, and `None` cannot be compared with a `str`. `sorted(['Al', 'Ann'], key=...)` gives `TypeError: '<' not supported between instances of 'str' and 'NoneType'`. With these 4 names it works because they are all longer than 2.

3. *Generators*. Read the code given below. Function `power_n_range` is implementing a *generator*. It will generate a sequence of `x` to the power of `n` where `x` is between `first` and `last`. Using a `for`-loop, iterate over the elements generated by `power_n_range` with different values for parameters.

```python
def power_n_range(first=0,last=1,n=1):
    for x in range(first,last):
        yield x**n
# complete the code here
```

**Answer** (note: the document numbers this exercise 3 again; in `main.py` it is higher order exercise 4):

```python
def power_n_range(first: int = 0, last: int = 1, n: int = 1) -> Iterator[int]:
    for x in range(first, last):
        yield x ** n


for value in power_n_range(1, 6, 2):
    print(value, end=" ")             # 1 4 9 16 25
print()
print(list(power_n_range(0, 4, 3)))   # [0, 1, 8, 27]
print(list(power_n_range()))          # [0] -> defaults: 0 ** 1 for x in range(0, 1)
print(list(power_n_range(5, 5, 2)))   # [] -> range(5, 5) is empty
```

Because of `yield`, calling `power_n_range(...)` does not run the body yet; it returns a *generator object*. Every time the `for`-loop asks for the next value, the function runs until the next `yield`, hands over that value and pauses there (the value of `x` is remembered). When the `range` is done, the generator stops and the `for`-loop ends. Nothing is stored in a list, so `power_n_range(0, 10 ** 12, 3)` costs no memory until you ask for values. A generator can only be iterated once: after one `for`-loop it is empty.
4. *Decorators*. Someone has implemented the following division function. If we test the functions carefully, we will realize that there will be an error if `b==0` (why?), for example: `division(10,0)`. Of course one solution is to change the implementation of the function. Another solution would be to decorate the currently existing one with a new feature that checks if it is not division by zero.

```python
def division(a,b):
    return a/b
```

Complete the following template such that it decorates our division function with a check.

```python
def division_fixed(func):
	def check_params(a,b):
		#todo: complete the code here
		pass

	return check_params


@division_fixed
def division(a,b):
    return a/b

print(division(10,2))
print(division(10,0)) # This must not raise an error
```

**Why does `division(10, 0)` give an error?** Dividing by zero is not defined, so Python raises `ZeroDivisionError: division by zero`.

**Answer:**

```python
from collections.abc import Callable
from functools import wraps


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


print(division(10, 2))  # 5.0
print(division(10, 0))  # Cannot divide 10 by zero, then None (no error)
```

`@division_fixed` above `def division` is short for `division = division_fixed(division)`. The decorator receives the original function as `func` and returns the inner function `check_params`, so from then on the name `division` points to `check_params`. `check_params` first checks `b`; only when it is not `0` it calls the original `func`. The inner function still knows `func` after `division_fixed` has returned (a *closure*). `@wraps(func)` copies the name and docstring of the original, otherwise `division.__name__` would be `'check_params'`. Returning `None` instead of a number makes clear that there is no answer; the caller can check `if result is None`.

<hr>

## Exercises Recursive Function:

1. Play [Tower of Hanoi](https://webgamesonline.com/towers-of-hanoi/).

**Answer:** Playing it, you notice that to move the biggest disk from A to C, all other disks must be on B first. That *is* the recursive definition: to move `n` disks from A to C, move `n - 1` disks from A to B (using C as spare), move the biggest disk from A to C, then move the `n - 1` disks from B to C (using A as spare). The base case is 0 disks: nothing to do. The minimum number of moves is `2 ** n - 1` (3 disks: 7 moves, 5 disks: 31 moves).

```python
def hanoi(disks: int, source: str, target: str, spare: str) -> list[tuple[str, str]]:
    if disks == 0:
        return []
    return (hanoi(disks - 1, source, spare, target)
            + [(source, target)]
            + hanoi(disks - 1, spare, target, source))


for move_number, (source, target) in enumerate(hanoi(3, "A", "C", "B"), start=1):
    print(f"Move {move_number}: {source} -> {target}")
# Move 1: A -> C
# Move 2: A -> B
# Move 3: C -> B
# Move 4: A -> C
# Move 5: B -> A
# Move 6: B -> C
# Move 7: A -> C
```
2. From elementary school we know $5^3=5 \times 5 \times 5$. But, we can also define it recursively: $5^3 = 5 \times 5^2$. Or in general we can define the concept of $m^n$ recursively: $m^n=m \times m^{(n-1)}$. Check the implementation below. Try the code. There is something missing which makes it incorrect. Fix the implementation.

```python
    def rec_power(m:int,n:int)->int:
        '''
        The function implements m to the power of n, recursively.
        '''
        return m*rec_power(m,n-1)
```

**What is missing:** a *base case*. Every call calls itself again with `n - 1`, also past `0` (`n = -1, -2, ...`), so the function never stops. After about 1000 calls Python stops it with `RecursionError: maximum recursion depth exceeded`. Mathematically `m ** 0 = 1`, so the recursion must stop at `n == 0` and return `1`. For a negative `n` the answer would not be an `int` (`2 ** -1 = 0.5`) and the recursion would never reach `0`, so the function refuses it.

```python
def rec_power(m: int, n: int) -> int:
    '''
    The function implements m to the power of n, recursively.
    '''
    if n < 0:
        raise ValueError("n must be 0 or larger")
    if n == 0:
        return 1
    return m * rec_power(m, n - 1)


print(rec_power(5, 3))   # 125 -> 5 * rec_power(5, 2) = 5 * 5 * rec_power(5, 1) = 5 * 5 * 5 * rec_power(5, 0) = 5 * 5 * 5 * 1
print(rec_power(7, 0))   # 1
print(rec_power(-2, 3))  # -8
```

Even with the base case, a very large `n` (for example `rec_power(2, 5000)`) still gives a `RecursionError`, because every call waits on the stack until the next one returns. For such cases a loop (or `m ** n`) is the better choice.

<hr>
