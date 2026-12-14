import sqlite3

STUDENTS: list[tuple] = [
    ("Alice", "Smith", "2000-01-15", "Amsterdam", 50),
    ("Bob", "Johnson", "1999-05-22", "Utrecht", 43),
    ("Charlie", "Brown", "2001-11-03", "The Hague", 19),
    ("John", "Doe", "1998-04-18", "Rotterdam", 0),
    ("Yuri", "Kuvalja", "2002-03-09", "Rotterdam", 47),
]


# # Exercise 1: connect, create the table and insert all students with executemany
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


# # Exercise 2: only the columns that are needed, in the order of the SELECT
# def names_and_cities(connection: sqlite3.Connection) -> list[str]:
#     return [f"{first_name} {last_name} ({city})"
#             for first_name, last_name, city in connection.execute("SELECT first_name, last_name, city FROM students")]


# # Exercise 3: WHERE with a placeholder, (city,) is a tuple with one value
# def students_in_city(connection: sqlite3.Connection, city: str) -> list[str]:
#     cursor = connection.execute("SELECT first_name FROM students WHERE city = ?", (city,))
#     return [row[0] for row in cursor.fetchall()]


# # Exercise 4: comparison combined with AND / OR
# def rich_students_in_city(connection: sqlite3.Connection, city: str, minimum: int) -> list[str]:
#     cursor = connection.execute("SELECT first_name FROM students WHERE city = ? AND points >= ?", (city, minimum))
#     return [row[0] for row in cursor]


# # Exercise 5: LIKE with '%' around the term means 'contains', case insensitive for a-z
# def search_last_name(connection: sqlite3.Connection, term: str) -> list[str]:
#     cursor = connection.execute("SELECT last_name FROM students WHERE last_name LIKE ?", (f"%{term}%",))
#     return [row[0] for row in cursor]


# # Exercise 6: IN needs one '?' per value, BETWEEN includes both ends
# def students_in_cities(connection: sqlite3.Connection, cities: list[str]) -> list[str]:
#     placeholders = ", ".join("?" for _ in cities)
#     cursor = connection.execute(f"SELECT first_name FROM students WHERE city IN ({placeholders})", cities)
#     return [row[0] for row in cursor]


# def born_between(connection: sqlite3.Connection, start: str, end: str) -> list[str]:
#     cursor = connection.execute(
#         "SELECT first_name FROM students WHERE date_of_birth BETWEEN ? AND ?", (start, end))
#     return [row[0] for row in cursor]


# # Exercise 7: fetchone gives one row or None when nothing matches
# def find_name_by_id(connection: sqlite3.Connection, student_id: int) -> str | None:
#     row = connection.execute("SELECT first_name FROM students WHERE id = ?", (student_id,)).fetchone()
#     return row[0] if row is not None else None


# # Exercise 8: sqlite3.Row makes a column readable by name and convertible to a dict
# def student_as_dict(connection: sqlite3.Connection, first_name: str) -> dict | None:
#     connection.row_factory = sqlite3.Row
#     row = connection.execute("SELECT * FROM students WHERE first_name = ?", (first_name,)).fetchone()
#     return dict(row) if row is not None else None


# # Exercise 9: never build SQL with an f-string from user input, use a placeholder
# def points_unsafe(connection: sqlite3.Connection, name: str) -> list[tuple]:
#     return connection.execute(f"SELECT first_name, points FROM students WHERE first_name = '{name}'").fetchall()


# def points_safe(connection: sqlite3.Connection, name: str) -> list[tuple]:
#     return connection.execute("SELECT first_name, points FROM students WHERE first_name = ?", (name,)).fetchall()


# Exercise 10: a record of the students table as an object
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


# Exercise 10: the only place with SQL, the rest of the program works with Student objects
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

    # the WHERE part only contains '?', the values go separately in parameters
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


if __name__ == "__main__":
    with StudentRepository() as repository:
        repository.fill(STUDENTS)
        city = input("Enter a city: ")
        students = repository.by_city(city.strip())
        if students:
            for student in students:
                print(student)
        else:
            print(f"No students found in {city.strip()}.")
