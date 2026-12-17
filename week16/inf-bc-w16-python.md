# Python 16: Master assignment.

**Introduction**: This document presents basic outlines for the master assignment. In the master assignment you use the knowledge of the past 15 weeks to complete a complete and large assignment as final step towards the assessment. The assignment will give you the oportunity to show your knowledge of the technical learning outcome for Basecamp.


## Topics:
- Basic Python (datatypes, functions, loops, if/else, collections) 
- Classes 
- SQL 
- JSON 
- CSV 
- Unit tests 

## Materials:

During the master assignment you can use the following resources:

- **BRef-01**: Book, Bill Lubanovic; "Introducing Python: Modern Computing in Simple Packages"; [Available here](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/)

- Previous exercises, problems and assignments

- Free research.

<hr>

## Preparation for the master assignment

**Overview:** week 16 has no new material. The master assignment combines everything of the past 15 weeks in one program, so this week is for repeating every topic and practising one complete "mini master assignment" in which all topics work together. The final product of this week is `week16/main.py`: it reads grades from `week16/grades.csv`, turns every row into a `Grade` object, stores them in SQLite, asks the database for averages, failed grades and a course overview, saves that as `week16/report.json` and tests it with `unittest`.

**Plan for the week:**

| Day | What | Result |
| :-- | :--- | :----- |
| 1 | Repeat basic Python and classes (weeks 1 - 9): functions, collections, `__init__`, methods, `@property`, `@classmethod` | `Grade` class with validation |
| 2 | Repeat files, CSV and JSON (weeks 10 - 11) | `read_grades()` and `export_report()` |
| 3 | Repeat SQLite (weeks 13 - 14): `CREATE`, `INSERT`, `SELECT ... GROUP BY ... ORDER BY`, `UPDATE`, `DELETE`, `COUNT`, `SUM`, `AVG` | `GradeRepository` class |
| 4 | Unit tests with `unittest` (`TestCase`, `setUp`, `assertEqual`, `assertRaises`) | `GradeRepositoryTests` |
| 5 | Run everything, read back old weeks for anything that is still unclear | working `main.py`, list of points to ask the coach |

### Checklist per topic (what I must be able to do without looking it up)

**Basic Python (datatypes, functions, loops, if/else, collections)**
- Convert input safely: `int()`/`float()` raise `ValueError` on bad text, so wrap them in `try/except ValueError`.
- A function does one thing and *returns* its result (testable) instead of printing it.
- Pick the right collection: `list` for order, `tuple` for a fixed record (a database row), `dict` for lookup by key (a csv row, a json object), `set` for unique values.
- Comprehensions: `[g.name for g in grades if not g.passed]`.

**Classes**
- `__init__` sets the attributes and is the right place to validate them: an invalid object can then never exist (`Grade("1", "A", "C", 11)` raises `ValueError`).
- `@property` for a value that is calculated from other attributes (`passed`), so it can never be out of date.
- `@classmethod` as an alternative constructor (`Grade.from_csv_row(row)`, like `Book.from_dict()` in week 11).
- One class, one responsibility: `Grade` knows what a valid grade is, `GradeRepository` knows the SQL.

**CSV**
- `csv.DictReader` uses the header as keys; every value is a `str`. Open with `newline=""` and an explicit `encoding`.
- A row with too few columns gets `None` as value, so check for that before using it.
- A Dutch decimal comma (`"4,5"`) must be quoted in the csv and replaced by a dot before `float()`.

**SQL (SQLite)**
- Always use `?` placeholders, never put values in the query with an f-string (SQL injection, quotes in names).
- `commit()` after a change, otherwise it is lost; `rowcount` tells how many rows an `UPDATE`/`DELETE` changed.
- `UNIQUE (student_number, course)` lets the database refuse a duplicate; Python sees it as `sqlite3.IntegrityError`.
- `GROUP BY` + `AVG`/`COUNT`/`SUM` let the database do the calculation; `SUM(grade >= 5.5)` counts the passed grades because a comparison is `1` or `0` in SQLite.

**JSON**
- `json.dump(data, file, indent=2)` writes, `json.load(file)` reads; only `dict`, `list`, `str`, `int`, `float`, `bool` and `None` can be saved, so an object needs a `to_dict()` first.
- A `tuple` comes back from json as a `list`.

**Unit tests**
- A test class inherits from `unittest.TestCase`; every method starting with `test_` is one test.
- `setUp()` runs before *every* test, so each test starts with a fresh in-memory database and tests cannot influence each other.
- Test the normal case, the boundaries (5.5 passed, 5.4 failed) and the errors (`assertRaises(ValueError)`).

### Practice master assignment: grade administration

**Problem:** a teacher has a csv file with grades (`student_number,name,course,grade`). Some rows are wrong. Make a program that reads the valid grades, stores them in a database, shows the average per student (best first), the failed grades (worst first) and per course how many grades there are and how many passed, and saves this report as json. A resit must be possible (update a grade) and a student can be removed.

**Design:**

| Part | Responsibility |
| :--- | :------------- |
| `Grade` | one validated grade (1.0 - 10.0, required fields), `passed`, `from_csv_row()`, `to_dict()` |
| `read_grades(path)` | csv -> list of `Grade`, plus the line numbers of the invalid rows |
| `GradeRepository` | all SQL: `add`, `add_all`, `average_per_student`, `failed`, `course_overview`, `update_grade`, `delete_student` |
| `export_report(repository, path)` | database -> json file, also returns the report |
| `GradeRepositoryTests` | unit tests with a fresh database per test |

**Output of `python main.py`** (with the provided `grades.csv`):

```
Read 8 valid grades, added 7, skipped lines [7, 10]
1004 Yuri     8.8
1001 Alice    7.8
1002 Bob      5.7
1003 Charlie  4.5
Failed: [('Charlie', 'Python', 4.5), ('Bob', 'Python', 5.4)]
Courses: {'Python': {'count': 4, 'passed': 2}, 'SQL': {'count': 3, 'passed': 3}}
...
Ran 6 tests in 0.002s

OK
```

- Line 7 (`abc`) and line 10 (`11`) are not valid grades and are skipped; the program does not crash on them.
- `"4,5"` (Dutch comma) is read as `4.5`.
- Bob has `Python` twice (line 4 and 11). The `UNIQUE` constraint keeps the first one, so 8 valid grades give 7 added. In a real assignment I would ask which one counts (the highest? the latest?) before choosing.
