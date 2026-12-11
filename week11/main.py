import json
from pathlib import Path

# import csv

# ENCODING: str = "utf-8"
# PASS_GRADE: float = 5.5
# STUDENT_FIELDS: list[str] = ["name", "class", "grade"]


# # Exercise 1: csv.reader gives every row as a list of strings, the header is the first row
# def read_rows(path) -> list[list[str]]:
#     with open(path, "r", encoding=ENCODING, newline="") as file:
#         return list(csv.reader(file))


# # Exercise 2: csv.DictReader uses the header as keys, values are still strings
# def read_students(path) -> list[dict]:
#     with open(path, "r", encoding=ENCODING, newline="") as file:
#         return [{**row, "grade": float(row["grade"])} for row in csv.DictReader(file)]


# # Exercise 3: search a term in every column of every record (case insensitive)
# def search_records(path, term: str) -> list[dict]:
#     with open(path, "r", encoding=ENCODING, newline="") as file:
#         return [row for row in csv.DictReader(file)
#                 if any(term.lower() in value.lower() for value in row.values())]


# # Exercise 4: extract one attribute of the records that match a condition
# def passed_students(path) -> list[str]:
#     return [student["name"] for student in read_students(path) if student["grade"] >= PASS_GRADE]


# # Exercise 5: modify an attribute of some records and write the whole file back
# def raise_prices(path, category: str, percentage: float) -> int:
#     with open(path, "r", encoding=ENCODING, newline="") as file:
#         reader = csv.DictReader(file)
#         fieldnames = reader.fieldnames
#         products = list(reader)
#     changed = 0
#     for product in products:
#         if product["category"] == category:
#             product["price"] = f"{float(product['price']) * (1 + percentage / 100):.2f}"
#             changed += 1
#     with open(path, "w", encoding=ENCODING, newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=fieldnames)
#         writer.writeheader()
#         writer.writerows(products)
#     return changed


# # Exercise 6: objects -> csv with DictWriter and a ';' delimiter (Dutch Excel)
# class Student:
#     def __init__(self, name: str, school_class: str, grade: float) -> None:
#         self.name = name
#         self.school_class = school_class
#         self.grade = grade

#     def to_row(self) -> dict:
#         return {"name": self.name, "class": self.school_class, "grade": self.grade}


# def write_students(path, students: list[Student], delimiter: str = ";") -> None:
#     with open(path, "w", encoding=ENCODING, newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS, delimiter=delimiter)
#         writer.writeheader()
#         writer.writerows(student.to_row() for student in students)


# # Exercise 8: walk through the nested objects of a json file
# def load_json(path) -> dict:
#     with open(path, "r", encoding=ENCODING) as file:
#         return json.load(file)


# def items_cheaper_than(path, max_price: float) -> list[str]:
#     menu = load_json(path)["menu"]
#     return [item["name"]
#             for meal in menu.values()
#             for item in meal["items"]
#             if item["price"] < max_price]


# # Exercise 9: modify values of some json objects and save the file again
# def save_json(path, data: dict) -> None:
#     with open(path, "w", encoding=ENCODING) as file:
#         json.dump(data, file, indent=2)


# def apply_discount(path, meal_time: str, percentage: float) -> None:
#     data = load_json(path)
#     for item in data["menu"][meal_time]["items"]:
#         item["price"] = round(item["price"] * (1 - percentage / 100), 2)
#     save_json(path, data)


# # Exercise 10: csv -> json, and an object that can save and load itself as json
# def csv_to_json(csv_path, json_path) -> int:
#     students = read_students(csv_path)
#     with open(json_path, "w", encoding=ENCODING) as file:
#         json.dump(students, file, indent=2)
#     return len(students)


# class Book:
#     def __init__(self, title: str, author: str, year: int) -> None:
#         self.title = title
#         self.author = author
#         self.year = year

#     def to_dict(self) -> dict:
#         return {"title": self.title, "author": self.author, "year": self.year}

#     @classmethod
#     def from_dict(cls, data: dict) -> "Book":
#         return cls(data["title"], data["author"], data["year"])


# def save_books(path, books: list[Book]) -> None:
#     with open(path, "w", encoding=ENCODING) as file:
#         json.dump([book.to_dict() for book in books], file, indent=2)


# def load_books(path) -> list[Book]:
#     with open(path, "r", encoding=ENCODING) as file:
#         return [Book.from_dict(data) for data in json.load(file)]


# Code analysis: fixed MenuManager
class MenuManager:
    def __init__(self, file_path):
        self.menu_data = self.load_menu(file_path)

    def load_menu(self, file_path):
        with open(file_path, 'r') as file:
            menu_data = json.load(file)
        return menu_data

    def display_meal_items(self, meal_time):
        # 'Lunch ' and 'lunch' are the same meal time as the key in the json file
        meal_time = meal_time.strip().lower()
        try:
            # the items are one level deeper: menu -> meal time -> items
            items = self.menu_data["menu"][meal_time]["items"]
            print(f"\n{meal_time.capitalize()} Menu:")
            for item in items:
                print(f"{item['name']}: ${item['price']:.2f}")
        except KeyError:
            print(f"\nNo menu found for {meal_time.capitalize()}.")

if __name__ == "__main__":
    # menu_data.json next to this file, so it works from any working directory
    file_path = Path(__file__).parent / "menu_data.json"
    menu_manager = MenuManager(file_path)

    user_input = input("Enter the meal time (breakfast, lunch, or dinner): ")
    menu_manager.display_meal_items(user_input)
