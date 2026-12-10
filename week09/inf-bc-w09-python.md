# Python 09: Everything is an Object.

**Introduction**: This document presents learning steps for Python 09. In Python 09, you will get introduced with classes and objects in Python. This will be the first step in Object Oriented Programming in Python.

**Note**: In this phase, it is expected the learner can divide the program into smaller learning steps. The goal and direction of the topics will be provided. The learning must take smaller steps towards the goals such that can implement solutions to the given problems and product(s).

## Materials:

The activities are designed based on these following references:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)
- **ORef-01**: Online Tutorial; Charles Severance; "Python for Everybody"; [Available here](https://books.trinket.io/pfe/index.html)


## Path:

### Step: Class and Object.

#### Goals:

```
After taking this step, you will be able to:
	1. interpret and implement Python programs with Python objects and classes: defining a class, instantiating an object, attributes and methods, initializing and object.
	2. understand the concepts of namespace and scope in Python programs.
```

#### What to Learn?


1. Using **BRef-01: Chapter 10** answer and experiment the following questions:
   1. What is an Object in Python?
   2. What is a class and how can you define a class in Python? Make an example.
   3. How can you create and use an object from a class? Experiment with examples.
   4. What are attributes? How they help programmers to encapsulate their data values?
   5. What is a method? Focus only on *instance methods*.
   5. How can you initialize an instance (object)? Implement a class with **__init__** method.

**Object:** In Python *everything* is an object: a number, a string, a list, a function and even a class. An object is a piece of data in memory with a type (what it is), a value (its data) and an identity (`id(...)`). The type decides which operations (methods) the object has.

```python
print(type(5), type("hi"), type([1, 2])) # <class 'int'> <class 'str'> <class 'list'>
print("hi".upper())                      # HI -> a str object has methods
```

**Class:** A class is the blueprint for objects: it describes which data (attributes) and which behaviour (methods) its objects get. You define one with the keyword `class`, by convention in CamelCase.

```python
class Cat:
    pass

whiskers = Cat()          # create (instantiate) an object from the class
print(type(whiskers))     # <class '__main__.Cat'>
print(isinstance(whiskers, Cat)) # True
```

**Creating and using objects:** Call the class like a function: `Cat()`. Every call creates a *new* object with its own identity, so two objects of the same class are different objects.

```python
a = Cat()
b = Cat()
print(a is b)  # False
```

**Attributes:** Attributes are the variables that belong to an object (`self.name`). Each object has its own attribute namespace (`obj.__dict__`), so changing the attribute of one object does not change another. Encapsulation means the data and the methods that work on that data live together in the object; the rest of the program uses the methods instead of changing the data directly, so the object can check that its data stays valid (see exercise 3 and 9 below).

**Method (instance method):** A function defined inside a class. Python passes the object itself automatically as the first parameter, which is called `self` by convention. `dog.bark()` is the same as `Dog.bark(dog)`.

**Initializing with `__init__`:** `__init__` is called automatically right after the object is created. It receives the arguments you pass to the class and is the place to set the starting attributes.

```python
class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"Hi, I am {self.name} and I am {self.age} years old"

yuri = Person("Yuri", 25)
print(yuri.greet())     # Hi, I am Yuri and I am 25 years old
print(yuri.__dict__)    # {'name': 'Yuri', 'age': 25}
```

**Namespace and scope with classes:** A class has its own namespace (class attributes), and every object has its own namespace (instance attributes). When you read `obj.x`, Python looks first in the object, then in the class. That is why a class attribute is shared by all objects until one object gets its own attribute with the same name (see exercise 6).


#### Exercises:

1. Design at least ten different exercises of your own. They should improve understanding topics of this step. Share your exercises with your learning community and practice.

**Exercise 1:** Create a class `Dog` with a `name` attribute and a method `bark()` that returns `"<name> says woof!"`.

```python
class Dog:
    def __init__(self, name: str) -> None:
        self.name = name

    def bark(self) -> str:
        return f"{self.name} says woof!"

rex = Dog("Rex")
print(rex.bark())  # Rex says woof!
```

**Exercise 2:** Create a class `Rectangle` with `width` and `height`, and methods `area()` and `perimeter()`.

```python
class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

rectangle = Rectangle(3, 4)
print(rectangle.area(), rectangle.perimeter())  # 12 14
```

**Exercise 3 (encapsulation):** Create a `BankAccount` that starts with balance 0. Only allow changes through `deposit()` and `withdraw()`; a negative deposit or withdrawing more than the balance raises a `ValueError`.

```python
class BankAccount:
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.balance = 0

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

account = BankAccount("Yuri")
account.deposit(100)
account.withdraw(30)
print(account.balance)  # 70
try:
    account.withdraw(100)
except ValueError as error:
    print(error)        # Insufficient funds
```

**Exercise 4 (own namespace per object):** Create a `Counter` class with `increment()` and `reset()`. Make two counters and show that they keep their own count.

```python
class Counter:
    def __init__(self) -> None:
        self.count = 0

    def increment(self) -> None:
        self.count += 1

    def reset(self) -> None:
        self.count = 0

first, second = Counter(), Counter()
first.increment()
first.increment()
second.increment()
print(first.count, second.count)  # 2 1
first.reset()
print(first.count, second.count)  # 0 1
```

**Exercise 5:** Create a `Student` with a list of grades. Add `add_grade()` (only 1 to 10 allowed) and `average()` (0.0 when there are no grades). Why must the list be created inside `__init__`?

```python
MAX_GRADE: int = 10

class Student:
    def __init__(self, name: str) -> None:
        self.name = name
        self.grades: list[float] = []

    def add_grade(self, grade: float) -> None:
        if not 1 <= grade <= MAX_GRADE:
            raise ValueError("Grade must be between 1 and 10")
        self.grades.append(grade)

    def average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

ann, bob = Student("Ann"), Student("Bob")
ann.add_grade(8)
ann.add_grade(7)
print(ann.average(), bob.average())  # 7.5 0.0
print(bob.grades)                    # []
```

Because `__init__` runs for every new object, every student gets a *new* empty list. A list defined at class level would be one list shared by all students.

**Exercise 6 (class vs instance attribute):** Create a class `Car` with a class attribute `wheels = 4` and a class attribute `created` that counts how many cars were made.

```python
class Car:
    wheels: int = 4
    created: int = 0

    def __init__(self, brand: str) -> None:
        self.brand = brand
        Car.created += 1

volvo, bmw = Car("Volvo"), Car("BMW")
print(Car.created)                # 2
bmw.wheels = 3                    # creates an instance attribute only on bmw
print(volvo.wheels, bmw.wheels)   # 4 3
print(Car.wheels)                 # 4
```

**Exercise 7:** Create a `Point` class with `__repr__` and a method `distance_to(other)` that takes another `Point`.

```python
import math

class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def distance_to(self, other: "Point") -> float:
        return math.hypot(other.x - self.x, other.y - self.y)

origin = Point(0, 0)
print(origin)                         # Point(0, 0)
print(origin.distance_to(Point(3, 4))) # 5.0
```

**Exercise 8 (objects inside objects):** Create a `Product` (name, price) and a `ShoppingCart` that holds products with a quantity. Add `total()` and `item_count()`.

```python
class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self) -> None:
        self.items: list[tuple[Product, int]] = []

    def add(self, product: Product, quantity: int = 1) -> None:
        self.items.append((product, quantity))

    def total(self) -> float:
        return sum(product.price * quantity for product, quantity in self.items)

    def item_count(self) -> int:
        return sum(quantity for _, quantity in self.items)

cart = ShoppingCart()
cart.add(Product("Apple", 0.5), 4)
cart.add(Product("Bread", 2.25))
print(cart.total(), cart.item_count())  # 4.25 5
```

**Exercise 9:** Create a `Temperature` class that stores Celsius and can convert to Fahrenheit and Kelvin. Creating a temperature below absolute zero must raise a `ValueError`.

```python
ABSOLUTE_ZERO_CELSIUS: float = -273.15

class Temperature:
    def __init__(self, celsius: float) -> None:
        if celsius < ABSOLUTE_ZERO_CELSIUS:
            raise ValueError("Temperature below absolute zero")
        self.celsius = celsius

    def to_fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

    def to_kelvin(self) -> float:
        return round(self.celsius - ABSOLUTE_ZERO_CELSIUS, 2)

boiling = Temperature(100)
print(boiling.to_fahrenheit(), boiling.to_kelvin())  # 212.0 373.15
try:
    Temperature(-300)
except ValueError as error:
    print(error)  # Temperature below absolute zero
```

**Exercise 10 (references):** Create a `Playlist` class. Assign it to a second variable and also make a `deepcopy`. Add a song through the second variable. Which playlists change?

```python
import copy

class Playlist:
    def __init__(self, name: str) -> None:
        self.name = name
        self.songs: list[str] = []

    def add_song(self, song: str) -> None:
        self.songs.append(song)

original = Playlist("Mix")
original.add_song("A")
alias = original              # same object, two names
clone = copy.deepcopy(original) # new, independent object
alias.add_song("B")
print(original.songs)         # ['A', 'B']
print(clone.songs)            # ['A']
print(alias is original, clone is original)  # True False
```

A variable does not contain the object, it refers to it. `alias = original` only makes a second name for the same object.

## Code Analysis

**Problem**: In a programming assignment, students are asked to implement a simple Python program where libraries can store books. Below, you can find a sample solution provided by one of the students.
- Without executing the code, read the code and try to predict what will be printed at the end.
- Run the code in your IDE. Does it print what you had predicted? If not, why?
- Debug the code carefully and fix the bug, if you find any. 


```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __repr__(self) -> str:
        return f'Title: {self.title} , Author: {self.author}'

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
    def add_books(self, books):
        self.books = books
    def display_books(self):
        print(f"Books in {self.name} Library:")
        for book in self.books:
            print(book)

def main():
    # Create Books
    book1 = Book('Introducing Python','Bill Lubanovic')
    book2 = Book('The Python Workbook','Ben Stephenson')
    book3 = Book('Learn Python Programming','Fabrizio Romano')
    book4 = Book('Fleunt Python','Luciano Ramalho')
    # Create libraries
    univ_lib = Library('University')
    city_lib = Library('City')
    # Add books to the libraries
    univ_lib.add_books([book1,book4])
    city_lib.add_books([book1,book3])
    univ_lib.add_books([book1,book2])
    city_lib.add_books([book3,book4])  
    # Display books in libraries
    univ_lib.display_books()
    city_lib.display_books()

main()
```

**Prediction (without running):** The University library gets `[book1, book4]` and the City library `[book1, book3]`, then they get more books, so I would expect University: Introducing Python, Fleunt Python, The Python Workbook and City: Introducing Python, Learn Python Programming, Fleunt Python.

**Actual output:**

```
Books in University Library:
Title: Introducing Python , Author: Bill Lubanovic
Title: The Python Workbook , Author: Ben Stephenson
Books in City Library:
Title: Learn Python Programming , Author: Fabrizio Romano
Title: Fleunt Python , Author: Luciano Ramalho
```

**Bug:** `add_books` does `self.books = books`. That *replaces* the list with the new list instead of adding to it, so every call throws away the books that were added before. Only the last call per library is visible.

**Fix:** add every book to the existing list. Because `book1` is added twice to the University library, I also skip books that are already there, otherwise it would be printed twice.

```python
    def add_books(self, books):
        for book in books:
            if book not in self.books:
                self.books.append(book)
```

**Output after the fix:**

```
Books in University Library:
Title: Introducing Python , Author: Bill Lubanovic
Title: Fleunt Python , Author: Luciano Ramalho
Title: The Python Workbook , Author: Ben Stephenson
Books in City Library:
Title: Introducing Python , Author: Bill Lubanovic
Title: Learn Python Programming , Author: Fabrizio Romano
Title: Fleunt Python , Author: Luciano Ramalho
```

A second (smaller) side effect of `self.books = books` is that the library keeps a reference to the list that the caller passed in, so if the caller changes that list later, the library changes too. Appending to the library's own list avoids that as well.
