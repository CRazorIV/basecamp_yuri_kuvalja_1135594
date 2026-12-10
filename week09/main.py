# import math

# MAX_GRADE: int = 10
# ABSOLUTE_ZERO_CELSIUS: float = -273.15


# # Exercise 1: a class with one attribute and one method
# class Dog:
#     def __init__(self, name: str) -> None:
#         self.name = name

#     def bark(self) -> str:
#         return f"{self.name} says woof!"


# # Exercise 2: methods that calculate with the attributes of the object
# class Rectangle:
#     def __init__(self, width: float, height: float) -> None:
#         self.width = width
#         self.height = height

#     def area(self) -> float:
#         return self.width * self.height

#     def perimeter(self) -> float:
#         return 2 * (self.width + self.height)


# # Exercise 3: methods protect the data (encapsulation), invalid changes raise an error
# class BankAccount:
#     def __init__(self, owner: str) -> None:
#         self.owner = owner
#         self.balance = 0

#     def deposit(self, amount: float) -> None:
#         if amount <= 0:
#             raise ValueError("Deposit must be positive")
#         self.balance += amount

#     def withdraw(self, amount: float) -> None:
#         if amount > self.balance:
#             raise ValueError("Insufficient funds")
#         self.balance -= amount


# # Exercise 4: every object has its own namespace, so its own count
# class Counter:
#     def __init__(self) -> None:
#         self.count = 0

#     def increment(self) -> None:
#         self.count += 1

#     def reset(self) -> None:
#         self.count = 0


# # Exercise 5: a list attribute created in __init__, so it is not shared between students
# class Student:
#     def __init__(self, name: str) -> None:
#         self.name = name
#         self.grades: list[float] = []

#     def add_grade(self, grade: float) -> None:
#         if not 1 <= grade <= MAX_GRADE:
#             raise ValueError("Grade must be between 1 and 10")
#         self.grades.append(grade)

#     def average(self) -> float:
#         if not self.grades:
#             return 0.0
#         return sum(self.grades) / len(self.grades)


# # Exercise 6: class attribute (shared) vs instance attribute (per object)
# class Car:
#     wheels: int = 4
#     created: int = 0

#     def __init__(self, brand: str) -> None:
#         self.brand = brand
#         Car.created += 1


# # Exercise 7: __repr__ and a method that takes another object of the same class
# class Point:
#     def __init__(self, x: float, y: float) -> None:
#         self.x = x
#         self.y = y

#     def __repr__(self) -> str:
#         return f"Point({self.x}, {self.y})"

#     def distance_to(self, other: "Point") -> float:
#         return math.hypot(other.x - self.x, other.y - self.y)


# # Exercise 8: composition, a cart holds Product objects
# class Product:
#     def __init__(self, name: str, price: float) -> None:
#         self.name = name
#         self.price = price


# class ShoppingCart:
#     def __init__(self) -> None:
#         self.items: list[tuple[Product, int]] = []

#     def add(self, product: Product, quantity: int = 1) -> None:
#         self.items.append((product, quantity))

#     def total(self) -> float:
#         return sum(product.price * quantity for product, quantity in self.items)

#     def item_count(self) -> int:
#         return sum(quantity for _, quantity in self.items)


# # Exercise 9: validate in __init__ so an object can never be invalid
# class Temperature:
#     def __init__(self, celsius: float) -> None:
#         if celsius < ABSOLUTE_ZERO_CELSIUS:
#             raise ValueError("Temperature below absolute zero")
#         self.celsius = celsius

#     def to_fahrenheit(self) -> float:
#         return self.celsius * 9 / 5 + 32

#     def to_kelvin(self) -> float:
#         return round(self.celsius - ABSOLUTE_ZERO_CELSIUS, 2)


# # Exercise 10: variables hold references to objects
# class Playlist:
#     def __init__(self, name: str) -> None:
#         self.name = name
#         self.songs: list[str] = []

#     def add_song(self, song: str) -> None:
#         self.songs.append(song)


# Code analysis: fixed Library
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
        for book in books:
            if book not in self.books:
                self.books.append(book)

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
