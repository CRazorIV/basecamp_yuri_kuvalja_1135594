# Python 07: Functions and Collective Structures.

**Introduction**: This document presents learning steps for Python 07. In Python 07, you will learn more in depth about tuples, lists, dictionaris and functions.

**Note:** Exercises of this learning path must be done using:

1. IDE: Using online resources [Visual Studio Code](https://code.visualstudio.com/docs) can be installed on your local machine.



## Materials:

The activities are designed based on these following references:
Python
- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)
- **ORef-01**: Online Tutorial; Charles Severance; "Python for Everybody"; [Available here](https://books.trinket.io/pfe/index.html)


## Path:

### Step-01: Functions (more).

#### Goals:

```
After taking this step, you will be able to: 
	1. understand the concepts of namespace and scope in Python programs.
	2. employ anonymous functions to filter and/or change a sequence of values.
```

#### What to Learn?

1. Using **BRef-01: Chapter 09** answer and experiment the following questions:
   1. What are *namespace* and *scope*? What is the scope of a function? Use examples to justify your answers.
   2. What is a `global` variable? What is a `local` variable? 
2. Often implementing your solutions you may need to use some important built-in functions: ```map(...)``` and ```filter(...)```. Study them first [here](https://www.brianheinold.net/python/python_book.html#section_map_filter_reduce) and practice a few small examples to understand how they work and when you might need them.

**Namespace and scope:** A namespace is a "dictionary" that maps names to objects. Every module has its own global namespace and every call of a function gets a new local namespace. The scope of a name is the part of the code where that name can be used. A name that is created inside a function only exists inside that function (local scope) and disappears when the function returns. Python looks up a name in the order Local -> Enclosing -> Global -> Built-in (LEGB).

**Global vs local:** A global variable is defined at the top level of a file and can be read everywhere in that file. A local variable is created inside a function and can only be used there. If you want to *assign* to a global variable inside a function you need the `global` keyword, otherwise Python creates a new local variable with the same name.

```python
greeting = "hi"          # global

def say_hello() -> None:
    name = "Yuri"        # local, only exists in say_hello
    print(greeting, name) # reading a global is allowed

say_hello()              # hi Yuri
# print(name)            # NameError: name 'name' is not defined
```

**map / filter:** `map(function, iterable)` applies the function to every item, `filter(function, iterable)` keeps only the items for which the function returns `True`. Both return a lazy iterator, so wrap them in `list(...)` to see the result.

```python
print(list(map(lambda n: n * 2, [1, 2, 3])))         # [2, 4, 6]
print(list(filter(lambda n: n % 2 == 0, [1, 2, 3]))) # [2]
```
 

#### Exercises:

1. Check the following code. Identify global variables and local variables. What do you expect to be printed? Modify the function to make it use the global x instead of the local x.


```python
x = 10 

def my_function():
    x = 5  
    print("Inside the function, x =", x)

my_function()
print("Outside the function, x =", x)
```

`x = 10` on the first line is a global variable. The `x = 5` inside `my_function` is a new local variable that only lives inside the function, it does not change the global `x`. Expected output:

```
Inside the function, x = 5
Outside the function, x = 10
```

To use the global `x` the function has to declare it with `global`. Now the assignment changes the global variable:

```python
x = 10 

def my_function():
    global x
    x = 5  
    print("Inside the function, x =", x)

my_function()
print("Outside the function, x =", x)
# Inside the function, x = 5
# Outside the function, x = 5
```

2. Complete the function that checks if the items in a given list are `True` for the given lambda. Return a list containing all `True` values.

```python
def check_with_lambda(lam, l):
    return [item for item in l if lam(item)]

x = lambda a : a < 10
y = [1,6,19,22,7]
print(check_with_lambda(x, y)) #[1,6,7]

x = lambda a : a[1] == 'b'
y = ["abc", "bcd", "ube", "cur"]
print(check_with_lambda(x, y)) #["abc","ube"]
```

3. There is a list of names given below. 
	1. Using `filter(...)`, write a program that provides a list containing the name(s) with more than 5 characters. 
	2. Using map(...), implement a program that converts all the names in the list to uppercase.

```python
names = ["Mia", "Alex", "Sarah", "Benjamin", "Eve", "Christopher", "Leo", "Isabella", "Max", "Jonathan"]
```

```python
MIN_NAME_LENGTH: int = 5

long_names: list[str] = list(filter(lambda name: len(name) > MIN_NAME_LENGTH, names))
print(long_names)  # ['Benjamin', 'Christopher', 'Isabella', 'Jonathan']

upper_names: list[str] = list(map(lambda name: name.upper(), names))
print(upper_names) # ['MIA', 'ALEX', 'SARAH', 'BENJAMIN', 'EVE', 'CHRISTOPHER', 'LEO', 'ISABELLA', 'MAX', 'JONATHAN']
```

4. Design two exercises of your own. They should improve understanding topics of this step.

**Exercise A:** Write a function that counts how many times it has been called, using a global variable.

```python
call_count: int = 0

def count_call() -> int:
    global call_count
    call_count += 1
    return call_count

count_call()
count_call()
print(call_count)  # 2
```

**Exercise B:** Given a list of prices, use `map()` to add 21% VAT to every price and `filter()` to keep only the prices above 20.

```python
prices: list[float] = [10.0, 25.5, 3.2, 100.0]
with_vat: list[float] = list(map(lambda price: round(price * 1.21, 2), prices))
print(with_vat)   # [12.1, 30.86, 3.87, 121.0]
expensive: list[float] = list(filter(lambda price: price > 20, with_vat))
print(expensive)  # [30.86, 121.0]
```

<hr>

### Step-02: Tuples and Lists (more).

#### Goals:

```
After taking this step, you will be able to:
	1. interpret and implement Python programs with Python Tuples and Lists: join(), list(), copy(), deepcopy(), slicing and list comprehension.
```

#### What to Learn?

1. Using **BRef-01: Chapter 07** answer and experiment the following questions:
   1. We have learned *join()* on a string. How does *join()* work in a list?
   2. How can we sort items of a list? Is this possible on a tuple?
   3. There are several ways to copy a list: *list(), slicing, copy()* and *deepcopy()*. Experiment different expamples for each technique.
   4. How can one build a list using *list comprehension* (for more check [here](https://www.brianheinold.net/python/python_book.html#section_list_comp))? Do we have *tuple comprehension*?

**join():** `join()` is a string method, so you call it on the separator and give it a list of strings: `", ".join(["a", "b", "c"])` gives `'a, b, c'`. All items must be strings.

**Sorting:** `list.sort()` sorts the list itself (in place) and returns `None`. `sorted(...)` returns a new sorted list and also works on a tuple, but a tuple itself cannot be sorted in place because it is immutable. Both accept `key=` and `reverse=`.

**Copying:** `list(a)`, `a[:]` and `a.copy()` all make a *shallow* copy: a new outer list, but nested objects are shared. `copy.deepcopy(a)` also copies the nested objects.

```python
import copy
a = [[1, 2], [3]]
b = list(a); c = a[:]; d = a.copy(); e = copy.deepcopy(a)
a[0].append(99)
print(b, c, d) # all three show [[1, 2, 99], [3]]
print(e)       # [[1, 2], [3]]
```

**List comprehension:** `[expression for item in iterable if condition]`, e.g. `[n * n for n in range(5) if n % 2 == 0]` gives `[0, 4, 16]`. There is no tuple comprehension: `(n * 2 for n in range(3))` is a *generator*, you have to wrap it: `tuple(n * 2 for n in range(3))` gives `(0, 2, 4)`.

#### Exercises:

1. The method `list.sort()` sorts a list ascending. Look up how to sort descending and try it.

`list.sort(reverse=True)`

3. Create a list containing at least three `tuples` containing some numbers. Print the last item of each tuple by looping through the list.

```python
my_tupled_list: list[tuple[int]] = [(1,2,3),(4,5,6),(7,8,9)]

def get_last_tuple_element(l1: list) -> list:

    values_list: list = []
    
    for items in l1:
        values_list.append(items[-1])
			
    return values_list


print(get_last_tuple_element(my_tupled_list))

assert get_last_tuple_element(my_tupled_list) == [3,6,9]


```

5. Complete the function that returns a list containing all the values from all tuples in the given list.

```python
def create_list_from_tuples(a):
    
    values_list: list = []

    for i in a:
        for items in i:
            values_list.append(items)
			
    return values_list

l = [(1,5,4),(1,2),(8,5,19,0)]
print(create_list_from_tuples(l))
#[1,5,4,1,2,8,5,19,0]
```

4. Take the list of tuples from the previous exercise. Sort the list ascending on the last item of each tuple.

```python
def sort_on_last_item(tuples: list[tuple]) -> list[tuple]:
    return sorted(tuples, key=lambda t: t[-1])

l = [(1,5,4),(1,2),(8,5,19,0)]
print(sort_on_last_item(l))
# [(8, 5, 19, 0), (1, 2), (1, 5, 4)]
```

5. Create a loop that creates a list containing tuples with the numbers 1 to 10 in pairs of 2. The result should be `[(1,2),(3,4),(5,6),(7,8),(9,10)]`.

```python
def create_pairs(max_number: int) -> list[tuple[int, int]]:
    pairs: list[tuple[int, int]] = []
    for number in range(1, max_number, 2):
        pairs.append((number, number + 1))
    return pairs

print(create_pairs(10))
# [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10)]
```

6. Take the list from the previous exercise. Remove the tuples in which the first item is an odd number. Use a lambda to determine this.

```python
def remove_odd_first(pairs: list[tuple[int, int]]) -> list[tuple[int, int]]:
    is_odd = lambda pair: pair[0] % 2 != 0
    return [pair for pair in pairs if not is_odd(pair)]

print(remove_odd_first(create_pairs(10)))    # []
print(remove_odd_first([(2,3),(1,4),(4,4)])) # [(2, 3), (4, 4)]
```

Every pair from the previous exercise starts with an odd number (1, 3, 5, 7, 9), so the result is an empty list. The second call shows that the even ones are kept.

7. Design two exercises of your own. They should improve understanding topics of this step.

**Exercise A:** Sort a list of words descending and print them as one string separated by commas using `join()`.

```python
words: list[str] = ["pear", "apple", "kiwi", "banana"]
words.sort(reverse=True)
print(", ".join(words))  # pear, kiwi, banana, apple
```

**Exercise B:** Show the difference between `copy()` and `deepcopy()` on a list of lists.

```python
import copy

grid: list[list[int]] = [[1, 2], [3, 4]]
shallow: list[list[int]] = grid.copy()
deep: list[list[int]] = copy.deepcopy(grid)
grid[0][0] = 99
print(shallow)  # [[99, 2], [3, 4]] -> inner lists are shared
print(deep)     # [[1, 2], [3, 4]]  -> completely independent
```

<hr>

### Step-03: Dictionaries and Sets (more).

#### Goals:

```
After taking this step, you will be able to:
	1. interpret and implement Python programs with Python Dictionaries and Sets: copy(), deepcopy(), dictionary comprehension, nested structures.
```

#### What to Learn?

1. Using **BRef-01: Chapter 08** answer and experiment the following questions:
   1. How do *copy()* and *deepcopy()* behave on dictionaries? What about sets?
   2. How does *dictionary comprehension* work? What about sets?
   3. Try to build the following nested structures:
	   - List of lists.
	   - Tuple of lists.
	   - Tuple of tuples.
	   - List of tuples

**copy() vs deepcopy():** `dict.copy()` makes a shallow copy: new keys/values container, but a mutable value (like a list) is shared with the original. `copy.deepcopy()` copies the nested values too. A set can only contain immutable (hashable) items, so for a set `copy()` and `deepcopy()` behave the same in practice.

```python
import copy
original = {"fruits": ["apple"], "count": 1}
shallow = original.copy()
deep = copy.deepcopy(original)
original["fruits"].append("pear")
original["count"] = 2
print(shallow) # {'fruits': ['apple', 'pear'], 'count': 1}
print(deep)    # {'fruits': ['apple'], 'count': 1}
```

**Dictionary / set comprehension:** `{key: value for item in iterable}` builds a dictionary, `{value for item in iterable}` builds a set.

```python
print({n: n ** 2 for n in range(1, 4)}) # {1: 1, 2: 4, 3: 9}
print({n % 3 for n in range(10)})      # {0, 1, 2}
```

**Nested structures:**

```python
list_of_lists = [[1, 2], [3, 4]]
tuple_of_lists = ([1, 2], [3, 4])     # the tuple is immutable, the lists inside are not
tuple_of_tuples = ((1, 2), (3, 4))
list_of_tuples = [(1, 2), (3, 4)]
tuple_of_lists[0].append(5)          # allowed -> ([1, 2, 5], [3, 4])
```

#### Exercises:

1. Complete the function to merge two lists into one dictionary.

```python
def merge_lists_into_dictionary(l1, l2):
    return dict(zip(l1, l2))

keys = ['red', 'green', 'blue']
values = ['#FF0000','#008000', '#0000FF']
result = merge_lists_into_dictionary(keys, values)
print(result) #{'red': '#FF0000', 'green': '#008000', 'blue': '#0000FF'}
```

2. Given is a list of dictionaries. Sadly the values are the wrong way around. The first value should be at the last key, second value at the second from last key, and so on. Create a function that switches these values for each list you could give it.

```python
def swith_the_values(l):
    keys = [key for d in l for key in d.keys()]
    values = [value for d in l for value in d.values()]
    return [{key: value} for key, value in zip(keys, reversed(values))]

x = [{'Math':81}, {'Physics':83}, {'Chemistry':87}, {'English': 42}]
print(swith_the_values(x))
#[{'Math':42}, {'Physics':87}, {'Chemistry':83}, {'English': 81}]
x = [{'a':'b'}, {'c':'d'}]
print(swith_the_values(x))
#[{'a':'d'}, {'c':'b'}]
```

3. Given is a dictionary with tuples. Complete to code to add all keys, at which the second Tuple value is Pass, to a list and return that list

```python
def create_status_list(l, status):
    return [subject for subject, (_, result) in l.items() if result == status]

def create_pass_list(l):
    return create_status_list(l, "Pass")

x = {'Math':(81,"Pass"), 'Physics':(50,"Fail"), 'Chemistry':(90,"Pass"), 'English': (42,"Fail")}
print(create_pass_list(x))
#["Math", "Chemistry"]
```

4. Based on the previous exercise. Write a new function that creates a list with failed subjects. Merge the two lists into a new dictionary with the correct keys. Result should be: `{'Pass':["Math", "Chemistry"], 'Fail':["Physics","English"]}`.

```python
def create_fail_list(l):
    return create_status_list(l, "Fail")

def create_result_dictionary(l):
    return merge_lists_into_dictionary(["Pass", "Fail"], [create_pass_list(l), create_fail_list(l)])

print(create_result_dictionary(x))
# {'Pass': ['Math', 'Chemistry'], 'Fail': ['Physics', 'English']}
```

5. Write a function that takes the dictionary from the previous exercise and turns each value into his own key:value pair. Sort the dictionary by the key. The result should be: `{'Chemistry': 'Pass', 'English': 'Fail', 'Math': 'Pass', 'Physics': 'Fail'}`;

```python
def result_per_subject(results):
    per_subject = {subject: status for status, subjects in results.items() for subject in subjects}
    return dict(sorted(per_subject.items()))

print(result_per_subject(create_result_dictionary(x)))
# {'Chemistry': 'Pass', 'English': 'Fail', 'Math': 'Pass', 'Physics': 'Fail'}
```

6. Test all the functions from the last few exercises if they still work given a different starting dictionary. If not, try to explain what went wrond and fix it.
A different dictionary could be:
`{'Soccer':(9, "Pass"), 'Snowboarding':(3, "Fail"), 'Tennis':(7, "Pass")}`.

```python
y = {'Soccer':(9, "Pass"), 'Snowboarding':(3, "Fail"), 'Tennis':(7, "Pass")}
print(create_pass_list(y))                             # ['Soccer', 'Tennis']
print(create_fail_list(y))                             # ['Snowboarding']
print(create_result_dictionary(y))                     # {'Pass': ['Soccer', 'Tennis'], 'Fail': ['Snowboarding']}
print(result_per_subject(create_result_dictionary(y))) # {'Snowboarding': 'Fail', 'Soccer': 'Pass', 'Tennis': 'Pass'}
```

All functions still work, because none of them use hardcoded subject names or a fixed number of items: they only look at the second value of each tuple. An empty dictionary also works and gives `{'Pass': [], 'Fail': []}`.

7. Design two exercises of your own. They should improve understanding topics of this step.

**Exercise A:** Use a dictionary comprehension to map every word of a sentence to its length, and a set comprehension to get the unique lengths.

```python
sentence: str = "the quick brown fox jumps over the lazy dog"
word_lengths: dict[str, int] = {word: len(word) for word in sentence.split()}
print(word_lengths)   # {'the': 3, 'quick': 5, 'brown': 5, 'fox': 3, 'jumps': 5, 'over': 4, 'lazy': 4, 'dog': 3}
unique_lengths: set[int] = {len(word) for word in sentence.split()}
print(unique_lengths) # {3, 4, 5}
```

**Exercise B:** Given a nested structure (dictionary of lists of tuples), calculate the average grade per student with a dictionary comprehension.

```python
students: dict[str, list[tuple[str, int]]] = {
    "Alice": [("Math", 8), ("Physics", 7)],
    "Bob": [("Math", 5), ("Physics", 6), ("English", 7)],
}
averages: dict[str, float] = {name: round(sum(grade for _, grade in courses) / len(courses), 1) for name, courses in students.items()}
print(averages)  # {'Alice': 7.5, 'Bob': 6.0}
```

## Code Analysis
1. Analyze the given code below without executing it. What will be the result of the program?

```python
name = "John"  

def greet_one():
    name = "Alice"  
    print("Hello", name)

def greet_two():
    print("Hello", name)  

greet_one()
greet_two()
```

```
Hello Alice
Hello John
```

`greet_one` creates a local `name = "Alice"` that hides the global one only inside that function. `greet_two` has no local `name`, so Python looks it up in the global scope and finds `"John"`. The global `name` is never changed.

2. One of the students has implemented the following code.
	- Apply Input/Output testing and see if the program works correctly.
	- Analyze the code (without execution) and see if you can detect the bug.
	- Debug the code and validate your finding.

```python
students = []

def add_student(name, age, grade):
    student = {
        'name': name,
        'age': age,
        'grade': grade
    }
    students.append(student)

def get_student(name):
    return list(filter(lambda s: s['name'] != name, students))

def get_students_by_grade(grade):
    return list(filter(lambda s: s['grade'] != grade, students))

def main():
    while True:
        print("Student Management System")
        print("1. Add Student")
        print("2. Search Student by Name")
        print("3. List Students by Grade")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            grade = input("Enter student grade: ")
            add_student(name, age, grade)
            print("Student added successfully!")

        elif choice == '2':
            name = input("Enter student name: ")
            student = get_student(name)
            if student:
                print("Student found:")
                print(f"Name: {student[0]['name']}")
                print(f"Age: {student[0]['age']}")
                print(f"Grade: {student[0]['grade']}")
            else:
                print("Student not found.")

        elif choice == '3':
            grade = input("Enter grade to filter students: ")
            students_by_grade = get_students_by_grade(grade)
            if students_by_grade:
                print(f"Students in grade {grade}:")
                for student in students_by_grade:
                    print(f"Name: {student['name']}, Age: {student['age']}")
            else:
                print("No students found in the given grade.")

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

main()
```

**Input/Output test** (add Alice, 20, A and Bob, 21, B):

| Input | Expected | Actual |
|---|---|---|
| `2` -> `Alice` | Student found: Alice | Student found: **Bob** |
| `3` -> `A` | Students in grade A: Alice | Students in grade A: **Bob** |

**Bug:** both lambdas use `!=` instead of `==`. `get_student` therefore returns every student *except* the one you search for, and `get_students_by_grade` returns every student that is *not* in the given grade. Searching a name that does not exist even shows a random other student instead of "Student not found.".

**Fix:**

```python
def get_student(name):
    return list(filter(lambda s: s['name'] == name, students))

def get_students_by_grade(grade):
    return list(filter(lambda s: s['grade'] == grade, students))
```

After the fix: searching `Alice` shows Alice (20, A), searching `Zed` shows "Student not found.", grade `A` lists only Alice and grade `C` shows "No students found in the given grade.".
