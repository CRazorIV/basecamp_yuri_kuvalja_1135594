# Python 13: Databases - part 1.

**Introduction**: This document presents learning steps for Python 13. In Python 13, you will learn the basics of implementing Python programs that can interact with databases.

**Note**: In this phase, it is expected the learner can plan and run the required learning process towards the goals of the week: making solutions to the given problems and product(s).

## Materials:

The activities are designed based on these following references:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)
- Free research.

## Path:

### Step: Databases.

#### Goals:

```
After taking this step, you will be able to:
	1. understand the concept of databases.
	2. understand and implement Python programs making basic queries in SQLite: SELECT x,y,z FROM t WHERE c.
```
#### What to learn?

1. Using **BRef-01, Chapter 16: Relational Databases** make a plan for the week to learn basics of Python programs interacting with relational databases.
	- Make an overview of the provided problems and final product.
	- Plan what you need to learn in order to provide your solutions.
	- Read proposed book chapter and practice basic steps.

**Overview of the problems and final product:** Arch Four is about programs that keep their data in a database instead of in a csv / json file. Week 13 has no separate problems in the repo; the problems and the product are in week 14: a `students` table (`id`, `first_name`, `last_name`, `date_of_birth`, `city`, `points`) that a Python program must create, fill and query with CRUD (`INSERT`, `SELECT ... WHERE`, `UPDATE`, `DELETE`) and aggregates (`GROUP BY`, `ORDER BY`, `SUM`, `COUNT`, `AVG`, `MAX`, `MIN`). Week 13 is the foundation for that: understand what a relational database is and read data from it with `SELECT x, y, z FROM t WHERE c`.

**Plan for the week:**

| Day | What | Result |
| :-- | :--- | :----- |
| 1 | Read BRef-01 ch. 16 up to "DB-API" and "SQLite": tables, rows, columns, primary key, SQL | concepts below |
| 2 | `sqlite3` module: `connect`, `cursor`, `execute`, `executemany`, `commit`, `close` | exercise 1 |
| 3 | `SELECT` with columns, `WHERE` with `=`, `<`, `>=`, `AND`, `OR`, `LIKE`, `IN`, `BETWEEN` | exercises 2 - 6 |
| 4 | `fetchone` / `fetchall`, `sqlite3.Row`, placeholders and SQL injection | exercises 7 - 9 |
| 5 | Put it together in a class (`StudentRepository`) that week 14 can extend with insert / update / delete | exercise 10, `week13/main.py` |

**What I need to learn for that:** the vocabulary of a relational database, enough SQL to make and read a table, and the Python DB-API (the standard interface every Python database driver follows, so the same code style works for SQLite, PostgreSQL, Oracle, ...).

**Concepts (BRef-01 ch. 16):**

- **Relational database:** data is stored in **tables** (relations). A **row** is one record, a **column** is one attribute with a type. A **primary key** is a column whose value is unique per row (`id`), a **foreign key** points to the primary key of another table. An **index** makes searching on a column faster.
- **Why a database and not a file:** many users at the same time, only the needed rows are read (no reading the whole file like with csv), the database checks the types and keys, and changes are done in **transactions** (all or nothing with `commit` / `rollback`).
- **SQL** is declarative: you say *what* you want (`SELECT name FROM students WHERE city = 'Rotterdam'`), the database decides *how* to find it. Keywords are case insensitive; by convention they are written in capitals.
- **SQLite** is a database in one file (or in memory with `":memory:"`) without a server, and Python has it built in (`import sqlite3`).
- **DB-API** steps: `connection = sqlite3.connect(path)` → `cursor = connection.cursor()` → `cursor.execute(sql, parameters)` → read with `fetchone()` / `fetchmany(n)` / `fetchall()` → `connection.commit()` after changes → `connection.close()`.
- **Placeholders:** never paste values into the SQL with an f-string. Use `?` (or `:name`) and give the values as a tuple / dict, then `sqlite3` escapes them (see exercise 9).

```python
import sqlite3

connection = sqlite3.connect(":memory:")  # a database that only lives in memory
cursor = connection.cursor()
cursor.execute("CREATE TABLE students (id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, city TEXT, points INTEGER)")
cursor.execute("INSERT INTO students (first_name, city, points) VALUES (?, ?, ?)", ("Alice", "Amsterdam", 50))
connection.commit()

cursor.execute("SELECT id, first_name, city FROM students WHERE points >= ?", (40,))
print(cursor.fetchall())  # [(1, 'Alice', 'Amsterdam')] -> every row is a tuple
connection.close()
```

#### Exercises:

Every exercise creates its own in-memory database with the students from week 14, so each block can run on its own.

```python
# shared setup, it is repeated at the top of every exercise
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection
```

`executemany` runs the same `INSERT` once for every tuple in the list. `connection.execute(...)` is a shortcut that makes a cursor, executes and returns that cursor.

**Exercise 1 (connect, create, insert, read all):** Make the database, count the rows and print all records with `SELECT *`.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

connection = create_database()
rows = connection.execute("SELECT * FROM students").fetchall()
print(len(rows))  # 5
print(rows[0])    # (1, 'Alice', 'Smith', '2000-01-15', 'Amsterdam', 50)
print(rows[-1])   # (5, 'Yuri', 'Kuvalja', '2002-03-09', 'Rotterdam', 47) -> id is filled in by AUTOINCREMENT
connection.close()
```

**Exercise 2 (select specific columns):** Only get the full name and the city of every student.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

connection = create_database()
for first_name, last_name, city in connection.execute("SELECT first_name, last_name, city FROM students"):
    print(f"{first_name} {last_name} ({city})")
# Alice Smith (Amsterdam)
# Bob Johnson (Utrecht)
# Charlie Brown (The Hague)
# John Doe (Rotterdam)
# Yuri Kuvalja (Rotterdam)
connection.close()
```

A cursor is iterable, so you can loop over it directly (row by row) instead of `fetchall()` (all rows in one list in memory). The tuple has the columns in the order of the `SELECT`.

**Exercise 3 (WHERE with a placeholder):** Write a function that returns the names of the students of one city.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

def students_in_city(connection: sqlite3.Connection, city: str) -> list[str]:
    cursor = connection.execute("SELECT first_name FROM students WHERE city = ?", (city,))
    return [row[0] for row in cursor.fetchall()]

connection = create_database()
print(students_in_city(connection, "Rotterdam"))  # ['John', 'Yuri']
print(students_in_city(connection, "rotterdam"))  # [] -> '=' on text is case sensitive
print(students_in_city(connection, "Delft"))      # [] -> no match gives an empty list, no error
connection.close()
```

`(city,)` with the comma is a tuple with one element; `(city)` would just be a string and `sqlite3` would see every letter as a parameter.

**Exercise 4 (comparison, AND / OR):** Who has at least 40 points? And who lives in Rotterdam *or* has less than 20 points?

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

connection = create_database()
print(connection.execute("SELECT first_name, points FROM students WHERE points >= ?", (40,)).fetchall())
# [('Alice', 50), ('Bob', 43), ('Yuri', 47)]
print(connection.execute(
    "SELECT first_name FROM students WHERE city = ? AND points >= ?", ("Rotterdam", 40)).fetchall())
# [('Yuri',)]
print(connection.execute(
    "SELECT first_name FROM students WHERE city = ? OR points < ?", ("Rotterdam", 20)).fetchall())
# [('Charlie',), ('John',), ('Yuri',)]
connection.close()
```

`AND` goes before `OR` (like `and` / `or` in Python), so use brackets when you mix them: `WHERE city = ? AND (points < ? OR points > ?)`.

**Exercise 5 (LIKE):** Search students whose last name contains a search term, like the search function of week 11 but now done by the database.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

def search_last_name(connection: sqlite3.Connection, term: str) -> list[str]:
    # '%' means: any number of characters, so '%term%' means 'contains term'
    cursor = connection.execute("SELECT last_name FROM students WHERE last_name LIKE ?", (f"%{term}%",))
    return [row[0] for row in cursor]

connection = create_database()
print(search_last_name(connection, "son"))  # ['Johnson']
print(search_last_name(connection, "O"))    # ['Johnson', 'Brown', 'Doe'] -> LIKE ignores upper/lower case (for a-z)
print(search_last_name(connection, ""))     # all 5 last names, '%%' matches everything
connection.close()
```

The `%` goes into the *value*, not into the SQL text, so the placeholder still protects against injection. `_` matches exactly one character (`'D_e'` matches `Doe`).

**Exercise 6 (IN and BETWEEN with dates):** Students from a list of cities, and students born in a period.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

def students_in_cities(connection: sqlite3.Connection, cities: list[str]) -> list[str]:
    # one '?' per city: 'IN (?, ?)' for two cities
    placeholders = ", ".join("?" for _ in cities)
    cursor = connection.execute(f"SELECT first_name FROM students WHERE city IN ({placeholders})", cities)
    return [row[0] for row in cursor]

def born_between(connection: sqlite3.Connection, start: str, end: str) -> list[str]:
    cursor = connection.execute(
        "SELECT first_name FROM students WHERE date_of_birth BETWEEN ? AND ?", (start, end))
    return [row[0] for row in cursor]

connection = create_database()
print(students_in_cities(connection, ["Utrecht", "The Hague"]))  # ['Bob', 'Charlie']
print(born_between(connection, "2000-01-01", "2001-12-31"))       # ['Alice', 'Charlie']
print(born_between(connection, "2000-01-15", "2000-01-15"))       # ['Alice'] -> BETWEEN includes both ends
connection.close()
```

SQLite has no real date type, the dates are stored as text. That works because the format `YYYY-MM-DD` sorts as text in the same order as in time. The f-string here only builds the `?, ?` part, never puts a value in the SQL.

**Exercise 7 (fetchone vs fetchall):** Find one student by `id`. What happens when the id does not exist?

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

def find_name_by_id(connection: sqlite3.Connection, student_id: int) -> str | None:
    row = connection.execute("SELECT first_name FROM students WHERE id = ?", (student_id,)).fetchone()
    return row[0] if row is not None else None

connection = create_database()
print(find_name_by_id(connection, 2))   # Bob
print(find_name_by_id(connection, 99))  # None -> fetchone() gives None, fetchall() would give []

cursor = connection.execute("SELECT first_name FROM students")
print(cursor.fetchone())    # ('Alice',)
print(cursor.fetchmany(2))  # [('Bob',), ('Charlie',)]
print(cursor.fetchall())    # [('John',), ('Yuri',)] -> only what is left, the cursor remembers its position
connection.close()
```

Because `id` is the primary key, there is at most one match, so `fetchone()` is the right choice.

**Exercise 8 (sqlite3.Row):** Tuples are hard to read (`row[4]`?). Set `row_factory` so a column can be read by name.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

connection = create_database()
connection.row_factory = sqlite3.Row
row = connection.execute("SELECT * FROM students WHERE first_name = ?", ("Yuri",)).fetchone()
print(row["city"], row["points"])  # Rotterdam 47
print(row[0])                      # 5 -> an index still works
print(row.keys())                  # ['id', 'first_name', 'last_name', 'date_of_birth', 'city', 'points']
print(dict(row))
# {'id': 5, 'first_name': 'Yuri', 'last_name': 'Kuvalja', 'date_of_birth': '2002-03-09', 'city': 'Rotterdam', 'points': 47}
connection.close()
```

`dict(row)` gives the same kind of record as `csv.DictReader` in week 11, so the code from week 11 can work with database rows too.

**Exercise 9 (SQL injection):** Why placeholders? Compare a query built with an f-string with the same query with `?`, with a "name" that a malicious user types.

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("""CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
        date_of_birth DATE, city TEXT, points INTEGER)""")
    connection.executemany(
        "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
        STUDENTS)
    connection.commit()
    return connection

def points_unsafe(connection: sqlite3.Connection, name: str) -> list[tuple]:
    # WRONG: the input becomes part of the SQL text
    return connection.execute(f"SELECT first_name, points FROM students WHERE first_name = '{name}'").fetchall()

def points_safe(connection: sqlite3.Connection, name: str) -> list[tuple]:
    # RIGHT: the input is only a value
    return connection.execute("SELECT first_name, points FROM students WHERE first_name = ?", (name,)).fetchall()

connection = create_database()
evil_input = "x' OR '1'='1"
print(len(points_unsafe(connection, evil_input)))  # 5 -> WHERE first_name = 'x' OR '1'='1' is always true
print(points_safe(connection, evil_input))         # [] -> nobody is called "x' OR '1'='1"
print(points_safe(connection, "O'Brien"))          # [] -> a quote in a normal name is no problem either
try:
    points_unsafe(connection, "O'Brien")
except sqlite3.OperationalError as error:
    print(error)                                   # near "Brien": syntax error
connection.close()
```

With the f-string, a user can read every record (or worse, change the query). A placeholder sends the value separately from the SQL, so it can never become SQL.

**Exercise 10 (a class around the database):** Make a `Student` class and a `StudentRepository` class that hides the SQL: the rest of the program asks for `Student` objects and does not need to know SQL. Week 14 can add `add`, `update` and `delete` to this class. (Also in `week13/main.py`.)

```python
import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]

class Student:
    def __init__(self, student_id: int, first_name: str, last_name: str,
                 date_of_birth: str, city: str, points: int) -> None:
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.date_of_birth = date_of_birth
        self.city = city
        self.points = points

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "Student":
        return cls(row["id"], row["first_name"], row["last_name"],
                   row["date_of_birth"], row["city"], row["points"])

    def __repr__(self) -> str:
        return f"Student({self.student_id}, {self.first_name} {self.last_name}, {self.city}, {self.points})"

class StudentRepository:
    COLUMNS: str = "id, first_name, last_name, date_of_birth, city, points"

    def __init__(self, path: str = ":memory:") -> None:
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("""CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
            date_of_birth DATE, city TEXT, points INTEGER)""")

    def fill(self, students: list[tuple]) -> None:
        self.connection.executemany(
            "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
            students)
        self.connection.commit()

    def _select(self, where: str = "1 = 1", parameters: tuple = ()) -> list[Student]:
        cursor = self.connection.execute(f"SELECT {self.COLUMNS} FROM students WHERE {where}", parameters)
        return [Student.from_row(row) for row in cursor]

    def all(self) -> list[Student]:
        return self._select()

    def by_id(self, student_id: int) -> Student | None:
        students = self._select("id = ?", (student_id,))
        return students[0] if students else None

    def by_city(self, city: str) -> list[Student]:
        return self._select("city = ?", (city,))

    def with_min_points(self, minimum: int) -> list[Student]:
        return self._select("points >= ?", (minimum,))

    def search_last_name(self, term: str) -> list[Student]:
        return self._select("last_name LIKE ?", (f"%{term}%",))

    def born_between(self, start: str, end: str) -> list[Student]:
        return self._select("date_of_birth BETWEEN ? AND ?", (start, end))

    def close(self) -> None:
        self.connection.close()

    # 'with StudentRepository() as repository:' closes the connection automatically
    def __enter__(self) -> "StudentRepository":
        return self

    def __exit__(self, *exception) -> None:
        self.close()

with StudentRepository() as repository:
    repository.fill(STUDENTS)
    print(len(repository.all()))              # 5
    print(repository.by_id(1))                # Student(1, Alice Smith, Amsterdam, 50)
    print(repository.by_id(99))               # None
    print(repository.by_city("Rotterdam"))    # [Student(4, John Doe, Rotterdam, 0), Student(5, Yuri Kuvalja, Rotterdam, 47)]
    print([student.first_name for student in repository.with_min_points(45)])  # ['Alice', 'Yuri']
    print([student.last_name for student in repository.search_last_name("o")])   # ['Johnson', 'Brown', 'Doe']
    print([student.first_name for student in repository.born_between("2000-01-01", "2001-12-31")])  # ['Alice', 'Charlie']
    print(repository.by_city("x' OR '1'='1"))  # [] -> the injection from exercise 9 does nothing
```

`_select` is the only method that builds a `SELECT`; the public methods only give a `WHERE` part with `?` and their values, so the placeholders still do the escaping. The leading `_` means: only for use inside the class.


<hr>

