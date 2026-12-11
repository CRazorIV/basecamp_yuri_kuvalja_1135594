# Python 11: Structured Data Files

**Introduction**: This document presents learning steps for Python 11. In Python 10, you have learned how to manipulate plain text files, i.e. files containing unstructured contents. But, often in software projects we face data values with a specific structure, like csv file. In Python 11, you will get introduced with files that contains more structured data values.

**Note**: In this phase, it is expected the learner can divide the program into smaller learning steps. The goal and direction of the topics will be provided. The student must take smaller steps towards the goals such that can implement solutions to the given problems and product(s).


## Materials:

The activities are designed based on these following references:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)
- **ORef-02**: Online Tutorial; Lucas Lofaro; "Working With JSON Data in Python"; [Available here](https://realpython.com/python-json/)
- **ORef-03**: Online Tutorial; Jon Fincher; "Reading and Writing CSV Files in Python"; [Available here](https://realpython.com/python-csv/)


## Path:

### Step: Tabular Text Files.

#### Goals:

```
After taking this step, you will be able to:
	1. interpret and implement Python programs using structured data files: reading / writing content from / to CSV / JSON files, processing / modifying content of CSV / JSON files.
```
#### What ro learn?

1. Using **BRef-01: Chapter 16**, **ORef-02** and **ORef-03** answer and experiment the following questions:
   1. What is a csv file? How can one read the content of a csv file?
   2. What is a JSON file? How can one read the content of a JSON file?
   3. Given a csv file, how can we process the records? Experiment with an example where:
	   - a specific term is being searched
	   - the values of specific attributes for some records are extracted.
	   - the values of specific attributes for some records are modified.
   4. Given a JSON file, how can we process the objects? Experiment with an example where:
	   - the values of specific attributes for some objects are extracted.
	   - the values of specific attributes for some objects are modified.

**1. CSV file:** CSV (Comma Separated Values) is a plain text file where every line is one record and the values (columns) are separated by a delimiter, usually `,` (in Dutch Excel often `;`). The first line is often a header with the column names. A value that contains the delimiter is put between quotes (`"Jan, de Vries"`), so do not just use `line.split(",")`: use the `csv` module. Open the file with `newline=""` so the `csv` module handles the line endings itself.

```python
import csv

with open("students.csv", "w", encoding="utf-8", newline="") as file:
    file.write('name,class,grade\nAnna,1A,7.5\n"Jan, de Vries",1B,6.0\n')

with open("students.csv", "r", encoding="utf-8", newline="") as file:
    for row in csv.reader(file):
        print(row)
# ['name', 'class', 'grade']
# ['Anna', '1A', '7.5']
# ['Jan, de Vries', '1B', '6.0']   -> the comma inside the quotes is not a separator

with open("students.csv", "r", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print(row["name"], float(row["grade"]))
# Anna 7.5
# Jan, de Vries 6.0
```

`csv.reader` gives every row as a `list` of strings, `csv.DictReader` uses the header as keys and gives a `dict` per row. All values are strings, so numbers must be converted (`float(row["grade"])`).

**2. JSON file:** JSON (JavaScript Object Notation) is a text format for structured (also nested) data: objects `{"key": value}`, arrays `[...]`, strings, numbers, `true`/`false` and `null`. It maps almost one-to-one to Python: object ↔ `dict`, array ↔ `list`, `true` ↔ `True`, `null` ↔ `None`. Keys must be strings in double quotes. With the `json` module: `json.load(file)` / `json.dump(data, file)` for files and `json.loads(text)` / `json.dumps(data)` for strings (the `s` stands for string).

```python
import json

with open("person.json", "w", encoding="utf-8") as file:
    file.write('{"name": "Yuri", "age": 20, "student": true, "courses": ["Python", "SQL"], "partner": null}')

with open("person.json", "r", encoding="utf-8") as file:
    person = json.load(file)
print(type(person), person)
# <class 'dict'> {'name': 'Yuri', 'age': 20, 'student': True, 'courses': ['Python', 'SQL'], 'partner': None}
print(person["courses"][0])  # Python
print(json.dumps({"name": "Yuri", "student": True, "partner": None}))
# {"name": "Yuri", "student": true, "partner": null}   -> back to JSON text
```

**3. Processing csv records:** read the records with `DictReader`, then use normal list/dict code. To *modify* a csv file you read everything, change the dicts and write the whole file again with `DictWriter` (a text file cannot be changed "in the middle").

```python
import csv

ENCODING: str = "utf-8"

with open("products.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,category,price\nApple,fruit,1.00\nBread,bakery,2.50\nPear,fruit,0.80\n")

with open("products.csv", "r", encoding=ENCODING, newline="") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    products = list(reader)

# search a specific term
print([product for product in products if "pear" in product["name"].lower()])
# [{'name': 'Pear', 'category': 'fruit', 'price': '0.80'}]

# extract specific attributes of some records
print([(product["name"], product["price"]) for product in products if product["category"] == "fruit"])
# [('Apple', '1.00'), ('Pear', '0.80')]

# modify specific attributes of some records and write them back
for product in products:
    if product["category"] == "fruit":
        product["price"] = f"{float(product['price']) * 1.10:.2f}"
with open("products.csv", "w", encoding=ENCODING, newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(products)
with open("products.csv", "r", encoding=ENCODING) as file:
    print(file.read(), end="")
# name,category,price
# Apple,fruit,1.10
# Bread,bakery,2.50
# Pear,fruit,0.88
```

**4. Processing JSON objects:** after `json.load` it is just nested dicts and lists, so you go deeper with `[key]` / `[index]` and loops. To modify, change the dicts and `json.dump` the whole structure back to the file.

```python
import json

ENCODING: str = "utf-8"

library = {"books": [
    {"title": "Introducing Python", "author": "Bill Lubanovic", "year": 2019, "available": True},
    {"title": "The Python Workbook", "author": "Ben Stephenson", "year": 2014, "available": False},
]}
with open("library.json", "w", encoding=ENCODING) as file:
    json.dump(library, file, indent=2)

with open("library.json", "r", encoding=ENCODING) as file:
    data = json.load(file)

# extract specific attributes of some objects
print([book["title"] for book in data["books"] if book["available"]])  # ['Introducing Python']

# modify specific attributes of some objects and save the file
for book in data["books"]:
    if book["year"] < 2015:
        book["available"] = True
with open("library.json", "w", encoding=ENCODING) as file:
    json.dump(data, file, indent=2)
with open("library.json", "r", encoding=ENCODING) as file:
    print([book["available"] for book in json.load(file)["books"]])  # [True, True]
```

#### Exercises:

1. Design at least ten different exercises of your own. They should improve understanding topics of this step. Share your exercises with your learning group and practice.

Every exercise creates the file(s) it needs first, so each block can run on its own.

**Exercise 1 (csv.reader):** Read a csv file as a list of rows. Separate the header from the data and print the number of records.

```python
import csv

ENCODING: str = "utf-8"

def read_rows(path: str) -> list[list[str]]:
    with open(path, "r", encoding=ENCODING, newline="") as file:
        return list(csv.reader(file))

with open("students.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,class,grade\nAnna,1A,7.5\nBram,1B,4.9\nYuri,1A,8.0\nDaan,1B,5.5\n")
header, *records = read_rows("students.csv")
print(header)        # ['name', 'class', 'grade']
print(len(records))  # 4
print(records[0])    # ['Anna', '1A', '7.5'] -> the grade is still a string
```

**Exercise 2 (csv.DictReader):** Read the students as dicts and convert the grade to a `float`. Calculate the average grade.

```python
import csv

ENCODING: str = "utf-8"

def read_students(path: str) -> list[dict]:
    with open(path, "r", encoding=ENCODING, newline="") as file:
        return [{**row, "grade": float(row["grade"])} for row in csv.DictReader(file)]

with open("students.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,class,grade\nAnna,1A,7.5\nBram,1B,4.9\nYuri,1A,8.0\nDaan,1B,5.5\n")
students = read_students("students.csv")
print(students[0])  # {'name': 'Anna', 'class': '1A', 'grade': 7.5}
print(round(sum(student["grade"] for student in students) / len(students), 2))  # 6.47
```

`{**row, "grade": ...}` copies all keys of the row and overwrites only `grade`.

**Exercise 3 (search a term):** Return every record where the search term appears in *any* column, case insensitive.

```python
import csv

ENCODING: str = "utf-8"

def search_records(path: str, term: str) -> list[dict]:
    with open(path, "r", encoding=ENCODING, newline="") as file:
        return [row for row in csv.DictReader(file)
                if any(term.lower() in value.lower() for value in row.values())]

with open("students.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,class,grade\nAnna,1A,7.5\nBram,1B,4.9\nYuri,1A,8.0\nDaan,1B,5.5\n")
print([row["name"] for row in search_records("students.csv", "1b")])  # ['Bram', 'Daan']
print(search_records("students.csv", "zzz"))                          # []
```

**Exercise 4 (extract attributes):** Give the names of the students that passed (grade `>= 5.5`).

```python
import csv

ENCODING: str = "utf-8"
PASS_GRADE: float = 5.5

def passed_students(path: str) -> list[str]:
    with open(path, "r", encoding=ENCODING, newline="") as file:
        return [row["name"] for row in csv.DictReader(file) if float(row["grade"]) >= PASS_GRADE]

with open("students.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,class,grade\nAnna,1A,7.5\nBram,1B,4.9\nYuri,1A,8.0\nDaan,1B,5.5\n")
print(passed_students("students.csv"))  # ['Anna', 'Yuri', 'Daan'] -> 5.5 exactly is a pass
```

Without `float(...)` the comparison would be between strings (`"10.0" >= "5.5"` is `False`, because `"1" < "5"`).

**Exercise 5 (modify records):** Raise the price of all products of one category by a percentage, write the file back and return how many products changed.

```python
import csv

ENCODING: str = "utf-8"

def raise_prices(path: str, category: str, percentage: float) -> int:
    with open(path, "r", encoding=ENCODING, newline="") as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        products = list(reader)
    changed = 0
    for product in products:
        if product["category"] == category:
            product["price"] = f"{float(product['price']) * (1 + percentage / 100):.2f}"
            changed += 1
    with open(path, "w", encoding=ENCODING, newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(products)
    return changed

with open("products.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,category,price\nApple,fruit,1.00\nBread,bakery,2.50\nPear,fruit,0.80\n")
print(raise_prices("products.csv", "fruit", 10))  # 2
with open("products.csv", "r", encoding=ENCODING) as file:
    print(file.read(), end="")
# name,category,price
# Apple,fruit,1.10
# Bread,bakery,2.50
# Pear,fruit,0.88
```

The file is read completely *before* it is opened with `"w"`, because `"w"` empties the file immediately.

**Exercise 6 (write objects to csv):** Create a `Student` class and write a list of students to a csv file with `;` as delimiter (what Dutch Excel expects).

```python
import csv

ENCODING: str = "utf-8"
STUDENT_FIELDS: list[str] = ["name", "class", "grade"]

class Student:
    def __init__(self, name: str, school_class: str, grade: float) -> None:
        self.name = name
        self.school_class = school_class
        self.grade = grade

    def to_row(self) -> dict:
        return {"name": self.name, "class": self.school_class, "grade": self.grade}

def write_students(path: str, students: list[Student], delimiter: str = ";") -> None:
    with open(path, "w", encoding=ENCODING, newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(student.to_row() for student in students)

write_students("students_nl.csv", [Student("Anna", "1A", 7.5), Student("Jan, de Vries", "1B", 6.0)])
with open("students_nl.csv", "r", encoding=ENCODING) as file:
    print(file.read(), end="")
# name;class;grade
# Anna;1A;7.5
# Jan, de Vries;1B;6.0   -> no quotes needed, the comma is not the delimiter now
```

**Exercise 7 (Python ↔ JSON types):** What happens with a tuple, a set and a dict with `int` keys when you convert them to JSON and back?

```python
import json

data = {"point": (1, 2), 1: "one"}
text = json.dumps(data)
print(text)              # {"point": [1, 2], "1": "one"}
print(json.loads(text))  # {'point': [1, 2], '1': 'one'} -> tuple became a list, key 1 became '1'
try:
    json.dumps({"tags": {"a", "b"}})
except TypeError as error:
    print(error)         # Object of type set is not JSON serializable
print(json.dumps({"city": "Zürich"}))                      # {"city": "Zürich"}
print(json.dumps({"city": "Zürich"}, ensure_ascii=False))  # {"city": "Zürich"}
```

So a JSON round trip does not always give back exactly the same Python data.

**Exercise 8 (extract from nested JSON):** From the restaurant menu (see Code Analysis) give the names of all items, of every meal time, that are cheaper than a given price.

```python
import json

ENCODING: str = "utf-8"

def load_json(path: str) -> dict:
    with open(path, "r", encoding=ENCODING) as file:
        return json.load(file)

def items_cheaper_than(path: str, max_price: float) -> list[str]:
    menu = load_json(path)["menu"]
    return [item["name"]
            for meal in menu.values()
            for item in meal["items"]
            if item["price"] < max_price]

menu = {"menu": {
    "breakfast": {"items": [{"name": "Pancakes", "price": 8.99}, {"name": "French Toast", "price": 7.49}]},
    "lunch": {"items": [{"name": "Caesar Salad", "price": 10.99}]},
}}
with open("menu.json", "w", encoding=ENCODING) as file:
    json.dump(menu, file)
print(items_cheaper_than("menu.json", 9))     # ['Pancakes', 'French Toast']
print(items_cheaper_than("menu.json", 7.49))  # [] -> 'cheaper than' does not include the price itself
```

**Exercise 9 (modify JSON objects):** Give a discount on all items of one meal time and save the menu.

```python
import json

ENCODING: str = "utf-8"

def load_json(path: str) -> dict:
    with open(path, "r", encoding=ENCODING) as file:
        return json.load(file)

def save_json(path: str, data: dict) -> None:
    with open(path, "w", encoding=ENCODING) as file:
        json.dump(data, file, indent=2)

def apply_discount(path: str, meal_time: str, percentage: float) -> None:
    data = load_json(path)
    for item in data["menu"][meal_time]["items"]:
        item["price"] = round(item["price"] * (1 - percentage / 100), 2)
    save_json(path, data)

save_json("menu.json", {"menu": {
    "breakfast": {"items": [{"name": "Pancakes", "price": 8.99}, {"name": "French Toast", "price": 7.49}]},
    "lunch": {"items": [{"name": "Caesar Salad", "price": 10.99}]},
}})
apply_discount("menu.json", "breakfast", 10)
data = load_json("menu.json")
print([item["price"] for item in data["menu"]["breakfast"]["items"]])  # [8.09, 6.74]
print(data["menu"]["lunch"]["items"][0]["price"])                      # 10.99 -> lunch is unchanged
```

**Exercise 10 (csv → JSON and objects ↔ JSON):** Convert the students csv to a JSON file. Then create a `Book` class that can be saved as JSON and loaded back as `Book` objects (JSON only knows dicts, so the class converts itself with `to_dict` / `from_dict`).

```python
import csv
import json

ENCODING: str = "utf-8"

def csv_to_json(csv_path: str, json_path: str) -> int:
    with open(csv_path, "r", encoding=ENCODING, newline="") as file:
        students = [{**row, "grade": float(row["grade"])} for row in csv.DictReader(file)]
    with open(json_path, "w", encoding=ENCODING) as file:
        json.dump(students, file, indent=2)
    return len(students)

class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year

    def to_dict(self) -> dict:
        return {"title": self.title, "author": self.author, "year": self.year}

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(data["title"], data["author"], data["year"])

with open("students.csv", "w", encoding=ENCODING, newline="") as file:
    file.write("name,class,grade\nAnna,1A,7.5\nBram,1B,4.9\n")
print(csv_to_json("students.csv", "students.json"))  # 2
with open("students.json", "r", encoding=ENCODING) as file:
    print(json.load(file)[1])  # {'name': 'Bram', 'class': '1B', 'grade': 4.9}

with open("books.json", "w", encoding=ENCODING) as file:
    json.dump([Book("Introducing Python", "Bill Lubanovic", 2019).to_dict()], file)
with open("books.json", "r", encoding=ENCODING) as file:
    books = [Book.from_dict(data) for data in json.load(file)]
print(type(books[0]).__name__, books[0].title, books[0].year)  # Book Introducing Python 2019
```


<hr>

## Code Analysis

There is a json file containing menu items of a resturant. An example of the content is given below.

```python
{
    "menu": {
      "breakfast": {
        "items": [
          {"name": "Pancakes", "price": 8.99},
          {"name": "Omelette", "price": 9.99},
          {"name": "French Toast", "price": 7.49}
        ]
      },
      "lunch": {
        "items": [
          {"name": "Caesar Salad", "price": 10.99},
          {"name": "Chicken Wrap", "price": 12.49},
          {"name": "Vegetarian Pizza", "price": 14.99}
        ]
      },
      "dinner": {
        "items": [
          {"name": "Grilled Salmon", "price": 18.99},
          {"name": "Steak with Potatoes", "price": 22.99},
          {"name": "Pasta Alfredo", "price": 15.99}
        ]
      }
    }
}
```

Students are asked to implement a program that inquires about the mealtime and prints items from the menu corresponding to the provided input. One of the solutions is provided below. The program raises an exception. Read the program, analyze the structure of the JSON file and help the student to solve the issue.

```python
import json

class MenuManager:
    def __init__(self, file_path):
        self.menu_data = self.load_menu(file_path)

    def load_menu(self, file_path):
        with open(file_path, 'r') as file:
            menu_data = json.load(file)
        return menu_data

    def display_meal_items(self, meal_time):
        try:
            items = self.menu_data["menu"]["items"]
            print(f"\n{meal_time.capitalize()} Menu:")
            for item in items:
                print(f"{item['name']}: ${item['price']:.2f}")
        except KeyError:
            print(f"\nNo menu found for {meal_time.capitalize()}.")

if __name__ == "__main__":
    file_path = "menu_data.json" 
    menu_manager = MenuManager(file_path)

    user_input = input("Enter the meal time (breakfast, lunch, or dinner): ")
    menu_manager.display_meal_items(user_input)
```

**What goes wrong:** the program is run with `menu_data.json` as a relative path, so it only works when you start it from the folder where the json file is; otherwise it stops with `FileNotFoundError: [Errno 2] No such file or directory: 'menu_data.json'` (that exception is not caught). With the file next to it (see `week11/menu_data.json`) it runs, but for *every* input it prints:

```
Enter the meal time (breakfast, lunch, or dinner): lunch

No menu found for Lunch.
```

**Structure of the JSON file:** `menu` is a dict with the meal times as keys, and *every meal time* has its own `items` list:

```
menu -> "breakfast" -> items -> [{name, price}, ...]
     -> "lunch"     -> items -> [...]
     -> "dinner"    -> items -> [...]
```

**Bug:** `self.menu_data["menu"]["items"]` skips the meal time level. `menu` has no key `"items"`, so it raises `KeyError: 'items'`, which is caught by `except KeyError` and turned into "No menu found". The `meal_time` parameter is only used in the printed text, never to look up the data. That is also why the bug is hard to see: the `try/except` hides the real error.

**Fix:** use the meal time as key: `self.menu_data["menu"][meal_time]["items"]`. I also `strip()` and `lower()` the input, because the keys in the file are lowercase, so `Lunch` or ` lunch ` should also work. For a meal time that does not exist (`brunch`) the `KeyError` is now the *correct* situation, and "No menu found" is the right message. In `week11/main.py` the file path is based on the location of `main.py` (`Path(__file__).parent`), so it works from any working directory.

```python
    def display_meal_items(self, meal_time):
        meal_time = meal_time.strip().lower()
        try:
            items = self.menu_data["menu"][meal_time]["items"]
            print(f"\n{meal_time.capitalize()} Menu:")
            for item in items:
                print(f"{item['name']}: ${item['price']:.2f}")
        except KeyError:
            print(f"\nNo menu found for {meal_time.capitalize()}.")
```

**Output after the fix:**

| Input | Output |
|---|---|
| `lunch` | `Lunch Menu:` / `Caesar Salad: $10.99` / `Chicken Wrap: $12.49` / `Vegetarian Pizza: $14.99` |
| ` Dinner ` | `Dinner Menu:` / `Grilled Salmon: $18.99` / `Steak with Potatoes: $22.99` / `Pasta Alfredo: $15.99` |
| `brunch` | `No menu found for Brunch.` |
