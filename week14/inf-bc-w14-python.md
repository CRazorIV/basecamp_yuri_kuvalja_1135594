# Python 14: Databases - part 2.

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
	2. understand and implement Python programs making basic queries in SQLite: SELECT x,y,z FROM t WHERE c GROUP BY x ORDER BY y, INSERT, UPDATE, DELETE, SUM, COUNT.
```
#### What to learn?

1. Using **BRef-01, Chapter 16: Relational Databases** make a plan for the week to learn basics of Python programs interacting with relational databases.
	- Make an overview of the provided problems and final product.
	- Plan what you need to learn in order to provide your solutions.
	- Read proposed book chapter and practice basic steps.

**Overview of the problems and final product:** week 14 builds on week 13. The problem is the `students` table described below: a Python program must be able to do all four CRUD operations on it (`INSERT`, `SELECT`, `UPDATE`, `DELETE`) and answer questions about the data as a whole with `GROUP BY`, `ORDER BY` and the aggregate functions `SUM`, `COUNT`, `AVG`, `MAX` and `MIN`. The final product is the `StudentRepository` class of week 13, extended with these operations (`week14/main.py`), so the rest of a program can work with `Student` objects without writing SQL.

**Plan for the week:**

| Day | What | Result |
| :-- | :--- | :----- |
| 1 | Read this document and BRef-01 ch. 16 again: `INSERT`, `UPDATE`, `DELETE`, transactions (`commit` / `rollback`) | exercises 1 - 2 |
| 2 | `UPDATE` and `DELETE` safely: always a `WHERE`, `rowcount`, `rollback` after a mistake | exercises 3 - 5 |
| 3 | `ORDER BY`, `LIMIT`, `COUNT` (and `NULL`) | exercises 6 - 7 |
| 4 | `GROUP BY`, `HAVING`, `SUM`, research `AVG`, `MAX`, `MIN` | exercises 8 - 9 |
| 5 | Extend `StudentRepository` with create / update / delete / aggregates and test it | exercise 10, `week14/main.py` |

**What I need to learn for that:** the SQL statements that *change* data, how a transaction works in `sqlite3` (a change is only saved after `commit()`), how to see how many rows a statement changed (`cursor.rowcount`) or which id a new row got (`cursor.lastrowid`), and how aggregate functions turn many rows into one value (or one value per group).


<hr>

#### What is a database

A **database** is an organized collection of data, generally stored and accessed electronically from a computer system. Databases are essential for managing large amounts of data efficiently. Here's an overview of key concepts:

**Data** refers to the raw facts and figures that are processed to obtain information. For example, a person's name, age, and address are pieces of data.

##### Tables
Databases organize data into tables, which are collections of related data entries. Each table consists of rows and columns.

- **Row**: A single, horizontal entity in a table (also known as a record).
- **Column**: A vertical attribute in a table (also known as a field).
- **Primary Key**: A primary key is a unique identifier for a record in a table. \
	No two rows can have the same primary key value. It ensures that each record can be uniquely identified.
- **Foreign Key**: A foreign key is a field (or a collection of fields) in one table that uniquely identifies a row of another table.
- **Indexes**: Indexes are used to speed up the retrieval of data from a database table by creating a separate data structure that can be searched efficiently.

##### SQL (Structured Query Language)
SQL is the standard language used to communicate with a database. It includes commands to create tables, insert data, query data, and more.

##### Creating tables
Let's assume we have a table for `students`, this table has 5 rows (`id`, `first_name`, `last_name`, `date_of_birth`, `city` and `points`).

| id   | first_name | last_name | date_of_birth | city      | points |
| :--- | :--------- | :-------- | :------------ | :-------- | :----- |
| 1    | Alice      | Smith     | 2000-01-15    | Amsterdam | 50     |
| 2    | Bob        | Johnson   | 1999-05-22    | Utrecht   | 43     |
| 3    | Charlie    | Brown     | 2001-11-03    | The Hague | 19     |

If we want to store this information in a database, we need to create this table first.\
This would reflect in the following SQL command:

```sql
CREATE TABLE students ( 
	id INTEGER PRIMARY KEY AUTOINCREMENT, 
	first_name TEXT, 
	last_name TEXT,
	date_of_birth DATE, 
	city TEXT,
	points INTEGER
);
```


###### CRUD Operations
CRUD stands for the four basic operations you can perform on data:

<br>

**Create**: Add new records.
```sql
INSERT INTO students (first_name, last_name, date_of_birth, city) 
VALUES ('John', 'Doe', '1998-04-18', 'Rotterdam');
```

<br>

**Read**: Retrieve and read existing records.
```sql
SELECT * FROM students;
```

The `*` in the above example is a wildcard, and will retrieve all fields from the table `students`.\
For our database this will mean we will get back records containing the fields:\
- `id`
- `first_name`
- `last_name`
- `date_of_birth`
- `city`
- `points`

You could also specify which fields you want (subset of fields):
```sql
SELECT first_name, last_name, city FROM students
```
This will retrieve all records from `students`, but will only return the `first_name, last_name, city` in each record.

<br>

To retrieve only specific students matching something `Rotterdam` as city for example, we can use the `WHERE` keyword in the `SELECT` statement:
```sql
SELECT first_name, last_name, city FROM students WHERE city = 'Rotterdam';
```
This will return only records that have a match on `city = 'Rotterdam'`, in our database this will reflect to:
| id   | first_name | last_name | date_of_birth | city      | points |
| :--- | :--------- | :-------- | :------------ | :-------- | :----- |
| 4    | John       | Doe       | 1998-04-18    | Rotterdam | 0      |


<br>

**Update**: Modify existing records.

Alice moved from Amsterdam to Rotterdam, so we need to `UPDATE` her record.

```sql
UPDATE students SET city = 'Rotterdam' WHERE id = 1;
```

*notice the `WHERE` condition here, if you leave it out it will update **ALL** records!* 


You can also update multiple fields at the same time, just seperate them by a `,` *(comma)*:\
For example, Alice moved to Rotterdam because she married John. We update her `city` but also her `last_name`:
```sql
UPDATE students SET last_name = 'Doe', city = 'Rotterdam' WHERE id = 1;
```

<br>

**Delete**: Remove records.

Sometimes a student leaves and we need to remove it's record from the database, we use `DELETE` for that.
```sql
DELETE FROM students WHERE id = 2;
```
*notice the `WHERE` condition here, if you leave it out it will delete **ALL** records!* 


###### Extra SQL Functions

**GROUP BY**

The `GROUP BY` clause groups rows that have the same values in specified columns into aggregated data.\
It’s often used with aggregate functions (like `COUNT`, `SUM`, `AVG`, `MAX`, `MIN`) to perform operations on each group of rows.

```sql
SELECT city, COUNT(*) as student_count FROM students GROUP BY city;
```
This query will count the number of students in each city.


<br>

**ORDER BY**

The `ORDER BY` clause is used to sort the result set by one or more columns.\
By default, it sorts in ascending order, but you can specify `DESC` for descending order.
```sql
SELECT first_name, last_name, city FROM students ORDER BY last_name ASC, first_name DESC;
```
This query will sort students by last name in ascending order and by first name in descending order.

<br>

**SUM**

The `SUM` function returns the total sum of a numeric column.\
It’s often used with the `GROUP BY` clause to sum values for groups.

```sql
SELECT city, SUM(points) as total_points FROM students GROUP BY city;
```

This query will sum the points of students in each city.

<br>

**COUNT**

The `COUNT` function returns the number of rows that match a specified condition.\
It’s commonly used to count the number of records in a table.

```sql
SELECT COUNT(*) as total_students FROM students;
```
This query will count the total number of students in the students table.


<br>

**AVG, MAX, MIN**
Beside `SUM` and `COUNT` there are more functions you could use: `AVG`, `MAX` and `MIN`.\
Do some research in what each functions does and how you could use them in your benefit.

**Research AVG, MAX, MIN:**

- `AVG(column)` gives the average of a numeric column (always a float, also for integers), often with `ROUND(AVG(column), 1)`.
- `MAX(column)` / `MIN(column)` give the largest / smallest value. They also work on text (alphabetical) and on ISO dates (`MIN(date_of_birth)` is the oldest student).
- All aggregate functions **skip `NULL`**: `AVG` of `50, NULL, 40` is `45.0`, not `30.0`. `COUNT(*)` counts rows, `COUNT(points)` only counts rows where `points` is not `NULL`.
- On an empty table (or when there are no matching rows), `AVG`, `MAX`, `MIN` and `SUM` give `NULL` (`None` in Python), `COUNT` gives `0`.
- With `GROUP BY` they give one value per group; `HAVING` filters on that value (`WHERE` filters rows *before* grouping, `HAVING` filters groups *after* grouping).

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (first_name TEXT, city TEXT, points INTEGER)")
connection.executemany("INSERT INTO students VALUES (?, ?, ?)",
                       [("Alice", "Amsterdam", 50), ("Bob", "Utrecht", None), ("Yuri", "Rotterdam", 40)])
print(connection.execute("SELECT AVG(points), MAX(points), MIN(points) FROM students").fetchone())
# (45.0, 50, 40) -> Bob's NULL is skipped, the average is (50 + 40) / 2
print(connection.execute("SELECT COUNT(*), COUNT(points) FROM students").fetchone())
# (3, 2)
print(connection.execute("SELECT MAX(first_name), MIN(city) FROM students").fetchone())
# ('Yuri', 'Amsterdam') -> also on text
print(connection.execute("SELECT AVG(points), SUM(points), COUNT(*) FROM students WHERE city = 'Delft'").fetchone())
# (None, None, 0) -> no rows
connection.close()
```

**Notes on the material (checked by running it):**

- "this table has 5 rows (`id`, ... `points`)": these are 6 *columns*; the example table has 3 rows.
- The `INSERT` of John Doe does not give a value for `points`, so the database stores `NULL`, not the `0` shown in the table below it. Give the value in the `INSERT`, or create the column with a default: `points INTEGER DEFAULT 0` (see exercise 1).
- `SELECT first_name, last_name, city FROM students WHERE city = 'Rotterdam'` only returns those 3 columns, not the 6 columns of the result table shown.

#### Exercises:

Every exercise creates its own in-memory database with the students of week 13 (the 3 of this document, John Doe and myself), so each block can run on its own.

**Exercise 1 (INSERT, lastrowid and NULL):** Add John Doe exactly like in the document. Which id does he get and what is in `points`?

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

def insert_student(connection: sqlite3.Connection, first_name: str, last_name: str,
                   date_of_birth: str, city: str) -> int:
    cursor = connection.execute(
        "INSERT INTO students (first_name, last_name, date_of_birth, city) VALUES (?, ?, ?, ?)",
        (first_name, last_name, date_of_birth, city))
    connection.commit()
    return cursor.lastrowid

connection = create_database()
new_id = insert_student(connection, "Eva", "de Jong", "2003-06-30", "Delft")
print(new_id)  # 6 -> lastrowid is the id AUTOINCREMENT gave the new row
print(connection.execute("SELECT points FROM students WHERE id = ?", (new_id,)).fetchone())  # (None,) -> NULL, not 0

connection.execute("CREATE TABLE students_default (id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, points INTEGER DEFAULT 0)")
connection.execute("INSERT INTO students_default (first_name) VALUES (?)", ("Eva",))
print(connection.execute("SELECT points FROM students_default").fetchone())  # (0,) -> with DEFAULT 0
connection.close()
```

**Exercise 2 (commit):** What happens with an `INSERT` when you close the connection without `commit()`?

```python
import os
import sqlite3
import tempfile

path = os.path.join(tempfile.mkdtemp(), "school.db")
connection = sqlite3.connect(path)
connection.execute("CREATE TABLE students (first_name TEXT)")
connection.execute("INSERT INTO students VALUES (?)", ("Alice",))
connection.commit()                                              # Alice is saved
connection.execute("INSERT INTO students VALUES (?)", ("Ghost",))
print(connection.execute("SELECT COUNT(*) FROM students").fetchone())  # (2,) -> this connection sees Ghost
connection.close()                                               # no commit() for Ghost

connection = sqlite3.connect(path)
print(connection.execute("SELECT first_name FROM students").fetchall())  # [('Alice',)] -> Ghost is gone
connection.close()
```

`sqlite3` starts a transaction for every `INSERT` / `UPDATE` / `DELETE`. Until `commit()` the change is only visible to this connection; `close()` without `commit()` throws it away (an implicit rollback).

**Exercise 3 (UPDATE and rowcount):** Alice moves to Rotterdam, then she marries John (two fields at once). How many rows changed? What happens with an id that does not exist?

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

def move_student(connection: sqlite3.Connection, student_id: int, city: str) -> int:
    cursor = connection.execute("UPDATE students SET city = ? WHERE id = ?", (city, student_id))
    connection.commit()
    return cursor.rowcount

def marry_student(connection: sqlite3.Connection, student_id: int, last_name: str, city: str) -> int:
    cursor = connection.execute(
        "UPDATE students SET last_name = ?, city = ? WHERE id = ?", (last_name, city, student_id))
    connection.commit()
    return cursor.rowcount

connection = create_database()
print(move_student(connection, 1, "Rotterdam"))           # 1
print(marry_student(connection, 1, "Doe", "Rotterdam"))   # 1
print(connection.execute("SELECT first_name, last_name, city FROM students WHERE id = 1").fetchone())
# ('Alice', 'Doe', 'Rotterdam')
print(move_student(connection, 99, "Delft"))              # 0 -> no error, just nothing changed
connection.close()
```

`rowcount` is the only way to know if an `UPDATE` / `DELETE` found something, because a `WHERE` without a match is not an error.

**Exercise 4 (UPDATE without WHERE and rollback):** Make the mistake the document warns about, see how many rows it changes, and undo it with `rollback()`.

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
cursor = connection.execute("UPDATE students SET points = 0")  # oops, no WHERE
print(cursor.rowcount)  # 5 -> every row
print(connection.execute("SELECT SUM(points) FROM students").fetchone())  # (0,)
connection.rollback()   # not committed yet, so it can be undone
print(connection.execute("SELECT SUM(points) FROM students").fetchone())  # (159,) -> 50 + 43 + 19 + 0 + 47
connection.close()
```

A good habit: first run the `WHERE` as a `SELECT` to see which rows it hits, then the `UPDATE` / `DELETE`, then `commit()`.

**Exercise 5 (DELETE):** Bob leaves the school. Delete him twice, and add a new student afterwards: does she get Bob's old id?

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

def delete_student(connection: sqlite3.Connection, student_id: int) -> int:
    cursor = connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
    connection.commit()
    return cursor.rowcount

connection = create_database()
print(delete_student(connection, 2))  # 1
print(delete_student(connection, 2))  # 0 -> already gone
print(connection.execute("SELECT COUNT(*) FROM students").fetchone())  # (4,)
cursor = connection.execute("INSERT INTO students (first_name, points) VALUES (?, ?)", ("Eva", 0))
print(cursor.lastrowid)  # 6 -> AUTOINCREMENT never gives an id again, not even a deleted one
connection.close()
```

That ids are never reused is important: another table (or a printed list) may still refer to id 2, and must not suddenly point to a different student.

**Exercise 6 (ORDER BY and LIMIT):** Sort like the document (`last_name ASC, first_name DESC`) and make a top 3 on points.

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
connection.execute("INSERT INTO students (first_name, last_name, city, points) VALUES ('Anna', 'Doe', 'Delft', 30)")
connection.execute("INSERT INTO students (first_name, last_name, city, points) VALUES ('Eva', 'de Jong', 'Delft', 30)")
print(connection.execute(
    "SELECT last_name, first_name FROM students ORDER BY last_name ASC, first_name DESC").fetchall())
# [('Brown', 'Charlie'), ('Doe', 'John'), ('Doe', 'Anna'), ('Johnson', 'Bob'), ('Kuvalja', 'Yuri'), ('Smith', 'Alice'), ('de Jong', 'Eva')]
print([row[0] for row in connection.execute(
    "SELECT last_name FROM students ORDER BY last_name COLLATE NOCASE")])
# ['Brown', 'de Jong', 'Doe', 'Doe', 'Johnson', 'Kuvalja', 'Smith'] -> with NOCASE 'de' comes before 'do'
print(connection.execute(
    "SELECT first_name, points FROM students ORDER BY points DESC LIMIT ?", (3,)).fetchall())
# [('Alice', 50), ('Yuri', 47), ('Bob', 43)]
connection.close()
```

The second column only decides when the first is equal (the two Does). By default SQLite sorts text by character code, so all capitals come before lowercase letters and `de Jong` ends up last; `COLLATE NOCASE` sorts without looking at upper/lower case.

**Exercise 7 (COUNT):** Count all students, the students with points, and the students in Rotterdam.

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
connection.execute("INSERT INTO students (first_name, city) VALUES ('Eva', 'Rotterdam')")  # points is NULL
print(connection.execute("SELECT COUNT(*) AS total_students FROM students").fetchone())  # (6,)
print(connection.execute("SELECT COUNT(points) FROM students").fetchone())               # (5,) -> NULL not counted
print(connection.execute("SELECT COUNT(*) FROM students WHERE city = ?", ("Rotterdam",)).fetchone())  # (3,)
print(connection.execute("SELECT COUNT(DISTINCT city) FROM students").fetchone())        # (4,) -> different cities
connection.close()
```

**Exercise 8 (GROUP BY, SUM, HAVING):** Per city the number of students and the total points, highest total first. Which cities have at least 2 students?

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
print(connection.execute("""SELECT city, COUNT(*) AS student_count, SUM(points) AS total_points
    FROM students GROUP BY city ORDER BY total_points DESC""").fetchall())
# [('Amsterdam', 1, 50), ('Rotterdam', 2, 47), ('Utrecht', 1, 43), ('The Hague', 1, 19)]
print(connection.execute(
    "SELECT city FROM students GROUP BY city HAVING COUNT(*) >= ?", (2,)).fetchall())
# [('Rotterdam',)]
print(connection.execute(
    "SELECT city, SUM(points) FROM students WHERE points > 0 GROUP BY city HAVING SUM(points) > 45").fetchall())
# [('Amsterdam', 50), ('Rotterdam', 47)] -> WHERE removes John before grouping, HAVING removes groups after
connection.close()
```

`AS total_points` gives the result column a name, which can be used in `ORDER BY` (and as key with `sqlite3.Row`). Every column in the `SELECT` must be in the `GROUP BY` or inside an aggregate function.

**Exercise 9 (AVG, MAX, MIN):** Average, highest and lowest points, the oldest student, and the average per city.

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
print(connection.execute(
    "SELECT ROUND(AVG(points), 1), MAX(points), MIN(points), MIN(date_of_birth) FROM students").fetchone())
# (31.8, 50, 0, '1998-04-18') -> 159 / 5 = 31.8, the oldest is born on 1998-04-18
print(connection.execute(
    "SELECT first_name FROM students WHERE points = (SELECT MAX(points) FROM students)").fetchone())
# ('Alice',) -> who has the maximum: a query inside a query
print(connection.execute(
    "SELECT city, AVG(points) FROM students GROUP BY city ORDER BY AVG(points) DESC").fetchall())
# [('Amsterdam', 50.0), ('Utrecht', 43.0), ('Rotterdam', 23.5), ('The Hague', 19.0)]
connection.execute("DELETE FROM students")
print(connection.execute("SELECT AVG(points), MAX(points), COUNT(*) FROM students").fetchone())
# (None, None, 0) -> empty table
connection.close()
```

**Exercise 10 (extend StudentRepository):** Extend the `StudentRepository` of week 13 with Create, Update, Delete, ordering and aggregates. (Also in `week14/main.py`, with the select methods of week 13.)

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
    UPDATABLE_COLUMNS: tuple[str, ...] = ("first_name", "last_name", "date_of_birth", "city", "points")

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

    def _select(self, where: str = "1 = 1", parameters: tuple = (), order_by: str = "id") -> list[Student]:
        cursor = self.connection.execute(
            f"SELECT {self.COLUMNS} FROM students WHERE {where} ORDER BY {order_by}", parameters)
        return [Student.from_row(row) for row in cursor]

    def by_id(self, student_id: int) -> Student | None:
        students = self._select("id = ?", (student_id,))
        return students[0] if students else None

    def add(self, first_name: str, last_name: str, date_of_birth: str, city: str, points: int = 0) -> Student:
        cursor = self.connection.execute(
            "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
            (first_name, last_name, date_of_birth, city, points))
        self.connection.commit()
        return Student(cursor.lastrowid, first_name, last_name, date_of_birth, city, points)

    def update(self, student_id: int, **changes) -> bool:
        if not changes:
            raise ValueError("Nothing to update.")
        unknown = [column for column in changes if column not in self.UPDATABLE_COLUMNS]
        if unknown:
            raise ValueError(f"Unknown column(s): {', '.join(unknown)}")
        assignments = ", ".join(f"{column} = ?" for column in changes)
        cursor = self.connection.execute(
            f"UPDATE students SET {assignments} WHERE id = ?", (*changes.values(), student_id))
        self.connection.commit()
        return cursor.rowcount == 1

    def add_points(self, student_id: int, points: int) -> bool:
        cursor = self.connection.execute(
            "UPDATE students SET points = points + ? WHERE id = ?", (points, student_id))
        self.connection.commit()
        return cursor.rowcount == 1

    def delete(self, student_id: int) -> bool:
        cursor = self.connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.connection.commit()
        return cursor.rowcount == 1

    def count(self) -> int:
        return self.connection.execute("SELECT COUNT(*) FROM students").fetchone()[0]

    def count_per_city(self) -> dict[str, int]:
        cursor = self.connection.execute(
            "SELECT city, COUNT(*) AS student_count FROM students GROUP BY city ORDER BY city")
        return {row["city"]: row["student_count"] for row in cursor}

    def total_points_per_city(self) -> dict[str, int]:
        cursor = self.connection.execute(
            "SELECT city, SUM(points) AS total_points FROM students GROUP BY city ORDER BY city")
        return {row["city"]: row["total_points"] for row in cursor}

    def ordered_by_name(self) -> list[Student]:
        return self._select(order_by="last_name ASC, first_name DESC")

    def top(self, amount: int) -> list[Student]:
        cursor = self.connection.execute(
            f"SELECT {self.COLUMNS} FROM students ORDER BY points DESC, id LIMIT ?", (amount,))
        return [Student.from_row(row) for row in cursor]

    def points_statistics(self) -> dict[str, float | int | None]:
        row = self.connection.execute(
            "SELECT ROUND(AVG(points), 1) AS average, MAX(points) AS maximum, MIN(points) AS minimum FROM students"
        ).fetchone()
        return {"average": row["average"], "maximum": row["maximum"], "minimum": row["minimum"]}

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> "StudentRepository":
        return self

    def __exit__(self, *exception) -> None:
        self.close()

with StudentRepository() as repository:
    repository.fill(STUDENTS)
    print(repository.add("Eva", "de Jong", "2003-06-30", "Delft"))  # Student(6, Eva de Jong, Delft, 0)
    print(repository.update(1, last_name="Doe", city="Rotterdam"))   # True
    print(repository.update(99, city="Delft"))                       # False -> id does not exist
    print(repository.add_points(3, 6), repository.by_id(3).points)   # True 25
    print(repository.delete(2), repository.delete(2))                # True False
    print(repository.count())                                        # 5
    print(repository.count_per_city())         # {'Delft': 1, 'Rotterdam': 3, 'The Hague': 1}
    print(repository.total_points_per_city())  # {'Delft': 0, 'Rotterdam': 97, 'The Hague': 25}
    print([student.first_name for student in repository.top(2)])     # ['Alice', 'Yuri']
    print(repository.points_statistics())      # {'average': 24.4, 'maximum': 50, 'minimum': 0}
    try:
        repository.update(1, **{"city = 'X' --": "Y"})
    except ValueError as error:
        print(error)                           # Unknown column(s): city = 'X' --
```

- `add` gives `points` the value `0` when it is not given, so the `NULL` problem of exercise 1 cannot happen through the class.
- `update` takes the columns as keyword arguments (`**changes` is a dict). Values go through `?`, but a column *name* cannot be a placeholder, so the name is checked against `UPDATABLE_COLUMNS` (a whitelist) before it is put in the SQL text. That also blocks injection through a column name (last line). `id` is not in the list, the primary key must never change.
- `add_points` lets the database do `points = points + ?`. Reading the points in Python, adding and writing them back would lose an update when two programs do that at the same time.
- `update`, `add_points` and `delete` return `rowcount == 1`, so the caller knows if the student existed (exercise 3 and 5).
- `top` sorts on `points DESC, id`, so students with the same points always come in the same order.
- `points_statistics` returns `None` values on an empty table instead of crashing (exercise 9).
