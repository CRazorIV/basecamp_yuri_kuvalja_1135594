import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]


# # Exercise 1: INSERT one record, lastrowid is the id AUTOINCREMENT gave it
# def create_database() -> sqlite3.Connection:
#     connection = sqlite3.connect(":memory:")
#     connection.execute("""CREATE TABLE students (
#         id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT, last_name TEXT,
#         date_of_birth DATE, city TEXT, points INTEGER)""")
#     connection.executemany(
#         "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
#         STUDENTS)
#     connection.commit()
#     return connection


# def insert_student(connection: sqlite3.Connection, first_name: str, last_name: str,
#                    date_of_birth: str, city: str) -> int:
#     cursor = connection.execute(
#         "INSERT INTO students (first_name, last_name, date_of_birth, city) VALUES (?, ?, ?, ?)",
#         (first_name, last_name, date_of_birth, city))
#     connection.commit()
#     return cursor.lastrowid


# # Exercise 2: without commit() the change is gone after close()
# def insert_without_commit(path: str) -> None:
#     connection = sqlite3.connect(path)
#     connection.execute("INSERT INTO students (first_name) VALUES (?)", ("Ghost",))
#     connection.close()


# # Exercise 3: UPDATE one or more fields, rowcount tells how many rows changed
# def move_student(connection: sqlite3.Connection, student_id: int, city: str) -> int:
#     cursor = connection.execute("UPDATE students SET city = ? WHERE id = ?", (city, student_id))
#     connection.commit()
#     return cursor.rowcount


# def marry_student(connection: sqlite3.Connection, student_id: int, last_name: str, city: str) -> int:
#     cursor = connection.execute(
#         "UPDATE students SET last_name = ?, city = ? WHERE id = ?", (last_name, city, student_id))
#     connection.commit()
#     return cursor.rowcount


# # Exercise 4: a mistake (UPDATE without WHERE) can be undone with rollback() before commit()
# def forget_where_and_rollback(connection: sqlite3.Connection) -> tuple[int, int]:
#     changed = connection.execute("UPDATE students SET points = 0").rowcount
#     connection.rollback()
#     still_zero = connection.execute("SELECT COUNT(*) FROM students WHERE points = 0").fetchone()[0]
#     return changed, still_zero


# # Exercise 5: DELETE with WHERE, a missing id deletes nothing (rowcount 0)
# def delete_student(connection: sqlite3.Connection, student_id: int) -> int:
#     cursor = connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
#     connection.commit()
#     return cursor.rowcount


# # Exercise 6: ORDER BY on more columns and LIMIT for a top n
# def ordered_names(connection: sqlite3.Connection) -> list[tuple]:
#     return connection.execute(
#         "SELECT last_name, first_name FROM students ORDER BY last_name ASC, first_name DESC").fetchall()


# def top_students(connection: sqlite3.Connection, amount: int) -> list[tuple]:
#     return connection.execute(
#         "SELECT first_name, points FROM students ORDER BY points DESC LIMIT ?", (amount,)).fetchall()


# # Exercise 7: COUNT(*) counts rows, COUNT(column) skips NULL values
# def count_students(connection: sqlite3.Connection) -> tuple[int, int]:
#     return connection.execute("SELECT COUNT(*), COUNT(points) FROM students").fetchone()


# # Exercise 8: GROUP BY makes one result row per city, HAVING filters on the aggregate
# def statistics_per_city(connection: sqlite3.Connection) -> list[tuple]:
#     return connection.execute("""SELECT city, COUNT(*) AS student_count, SUM(points) AS total_points
#         FROM students GROUP BY city ORDER BY total_points DESC""").fetchall()


# def cities_with_more_students(connection: sqlite3.Connection, minimum: int) -> list[str]:
#     cursor = connection.execute(
#         "SELECT city FROM students GROUP BY city HAVING COUNT(*) >= ?", (minimum,))
#     return [row[0] for row in cursor]


# # Exercise 9: AVG, MAX and MIN (also on dates, they are ISO text)
# def points_overview(connection: sqlite3.Connection) -> tuple:
#     return connection.execute(
#         "SELECT ROUND(AVG(points), 1), MAX(points), MIN(points), MIN(date_of_birth) FROM students").fetchone()


# Exercise 10: a record of the students table as an object (same as week 13)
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


# Exercise 10: the repository of week 13 extended with Create, Update, Delete and aggregates
class StudentRepository:
    COLUMNS: str = "id, first_name, last_name, date_of_birth, city, points"
    # a column name cannot be a '?' placeholder, so only these names may be used in an UPDATE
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

    # --- Read (week 13) ---
    # the WHERE part only contains '?', the values go separately in parameters
    def _select(self, where: str = "1 = 1", parameters: tuple = (), order_by: str = "id") -> list[Student]:
        cursor = self.connection.execute(
            f"SELECT {self.COLUMNS} FROM students WHERE {where} ORDER BY {order_by}", parameters)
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

    # --- Create ---
    # points default to 0 here, without a value the database would store NULL
    def add(self, first_name: str, last_name: str, date_of_birth: str, city: str, points: int = 0) -> Student:
        cursor = self.connection.execute(
            "INSERT INTO students (first_name, last_name, date_of_birth, city, points) VALUES (?, ?, ?, ?, ?)",
            (first_name, last_name, date_of_birth, city, points))
        self.connection.commit()
        return Student(cursor.lastrowid, first_name, last_name, date_of_birth, city, points)

    # --- Update ---
    # update(1, last_name="Doe", city="Rotterdam") -> True when a row with that id was changed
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

    # the calculation happens in the database, so two programs adding points at once do not overwrite each other
    def add_points(self, student_id: int, points: int) -> bool:
        cursor = self.connection.execute(
            "UPDATE students SET points = points + ? WHERE id = ?", (points, student_id))
        self.connection.commit()
        return cursor.rowcount == 1

    # --- Delete ---
    def delete(self, student_id: int) -> bool:
        cursor = self.connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.connection.commit()
        return cursor.rowcount == 1

    # --- Aggregates and ordering ---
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

    # AVG, MAX and MIN give NULL (None) on an empty table
    def points_statistics(self) -> dict[str, float | int | None]:
        row = self.connection.execute(
            "SELECT ROUND(AVG(points), 1) AS average, MAX(points) AS maximum, MIN(points) AS minimum FROM students"
        ).fetchone()
        return {"average": row["average"], "maximum": row["maximum"], "minimum": row["minimum"]}

    def close(self) -> None:
        self.connection.close()

    # 'with StudentRepository() as repository:' closes the connection automatically
    def __enter__(self) -> "StudentRepository":
        return self

    def __exit__(self, *exception) -> None:
        self.close()


if __name__ == "__main__":
    with StudentRepository() as repository:
        repository.fill(STUDENTS)
        print(repository.add("Eva", "de Jong", "2003-06-30", "Delft"))
        repository.update(1, last_name="Doe", city="Rotterdam")
        repository.delete(2)
        for student in repository.ordered_by_name():
            print(student)
        print(repository.count_per_city())
        print(repository.total_points_per_city())
        print(repository.points_statistics())
