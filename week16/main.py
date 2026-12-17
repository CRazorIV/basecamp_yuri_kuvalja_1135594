import csv
import json
import sqlite3
import unittest
from pathlib import Path

ENCODING = "utf-8"
MIN_GRADE = 1.0
MAX_GRADE = 10.0
PASS_GRADE = 5.5
DATA_FOLDER = Path(__file__).parent
CSV_PATH = DATA_FOLDER / "grades.csv"
REPORT_PATH = DATA_FOLDER / "report.json"


# Practice master assignment: grades from a csv file -> objects -> SQLite -> json report, with unit tests


# One grade of one student for one course, validated when the object is made
class Grade:
    def __init__(self, student_number: str, name: str, course: str, grade: float) -> None:
        self.student_number = student_number.strip()
        self.name = name.strip()
        self.course = course.strip()
        self.grade = float(grade)
        if not self.student_number or not self.name or not self.course:
            raise ValueError("student number, name and course are required")
        if not MIN_GRADE <= self.grade <= MAX_GRADE:
            raise ValueError(f"grade must be between {MIN_GRADE} and {MAX_GRADE}, got {self.grade}")

    @property
    def passed(self) -> bool:
        return self.grade >= PASS_GRADE

    # csv values are always strings, a Dutch '6,5' is accepted as 6.5
    @classmethod
    def from_csv_row(cls, row: dict) -> "Grade":
        if None in row.values():
            raise ValueError("row has missing columns")
        return cls(row["student_number"], row["name"], row["course"], float(row["grade"].replace(",", ".")))

    def to_dict(self) -> dict:
        return {"student_number": self.student_number, "name": self.name, "course": self.course,
                "grade": self.grade, "passed": self.passed}


# Read all valid grades, remember the line numbers of the rows that are not valid (header is line 1)
def read_grades(path: Path) -> tuple[list[Grade], list[int]]:
    grades: list[Grade] = []
    invalid_lines: list[int] = []
    with open(path, "r", encoding=ENCODING, newline="") as file:
        for line_number, row in enumerate(csv.DictReader(file), start=2):
            try:
                grades.append(Grade.from_csv_row(row))
            except ValueError:
                invalid_lines.append(line_number)
    return grades, invalid_lines


# All SQL lives in this class, the rest of the program only works with Grade objects
class GradeRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection
        self.connection.execute("""CREATE TABLE IF NOT EXISTS grades (
            id INTEGER PRIMARY KEY AUTOINCREMENT, student_number TEXT NOT NULL, name TEXT NOT NULL,
            course TEXT NOT NULL, grade REAL NOT NULL, UNIQUE (student_number, course))""")
        self.connection.commit()

    # A second grade for the same student and course is refused by the UNIQUE constraint
    def add(self, grade: Grade) -> bool:
        try:
            self.connection.execute(
                "INSERT INTO grades (student_number, name, course, grade) VALUES (?, ?, ?, ?)",
                (grade.student_number, grade.name, grade.course, grade.grade))
        except sqlite3.IntegrityError:
            return False
        self.connection.commit()
        return True

    def add_all(self, grades: list[Grade]) -> int:
        return sum(self.add(grade) for grade in grades)

    # GROUP BY gives one row per student, best average first, equal averages by student number
    def average_per_student(self) -> list[tuple[str, str, float]]:
        rows = self.connection.execute(
            """SELECT student_number, name, AVG(grade) FROM grades
               GROUP BY student_number, name ORDER BY AVG(grade) DESC, student_number""").fetchall()
        return [(number, name, round(average, 1)) for number, name, average in rows]

    # Lowest grade first, those students need help first
    def failed(self) -> list[Grade]:
        rows = self.connection.execute(
            "SELECT student_number, name, course, grade FROM grades WHERE grade < ? ORDER BY grade, student_number",
            (PASS_GRADE,)).fetchall()
        return [Grade(*row) for row in rows]

    # COUNT(*) counts all grades, SUM over a condition counts the passed ones (true = 1, false = 0)
    def course_overview(self) -> dict[str, dict[str, int]]:
        rows = self.connection.execute(
            "SELECT course, COUNT(*), SUM(grade >= ?) FROM grades GROUP BY course ORDER BY course",
            (PASS_GRADE,)).fetchall()
        return {course: {"count": count, "passed": passed} for course, count, passed in rows}

    # A resit: the new grade is checked by the Grade class before the UPDATE
    def update_grade(self, student_number: str, course: str, new_grade: float) -> int:
        Grade(student_number, "check", course, new_grade)
        cursor = self.connection.execute(
            "UPDATE grades SET grade = ? WHERE student_number = ? AND course = ?",
            (float(new_grade), student_number, course))
        self.connection.commit()
        return cursor.rowcount

    def delete_student(self, student_number: str) -> int:
        cursor = self.connection.execute("DELETE FROM grades WHERE student_number = ?", (student_number,))
        self.connection.commit()
        return cursor.rowcount


# Save the report as json and return it, so the caller can also print it
def export_report(repository: GradeRepository, path: Path) -> dict:
    report = {
        "averages": [{"student_number": number, "name": name, "average": average}
                     for number, name, average in repository.average_per_student()],
        "failed": [grade.to_dict() for grade in repository.failed()],
        "courses": repository.course_overview(),
    }
    with open(path, "w", encoding=ENCODING) as file:
        json.dump(report, file, indent=2)
    return report


# Unit tests: every test gets a fresh in-memory database from setUp()
class GradeRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = GradeRepository(sqlite3.connect(":memory:"))
        self.repository.add_all([Grade("1", "Ann", "Python", 8), Grade("1", "Ann", "SQL", 6),
                                 Grade("2", "Bob", "Python", 4)])

    def test_grade_out_of_range_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            Grade("3", "Cas", "Python", 11)

    def test_duplicate_grade_is_not_added(self) -> None:
        self.assertFalse(self.repository.add(Grade("1", "Ann", "Python", 9)))

    def test_average_per_student(self) -> None:
        self.assertEqual(self.repository.average_per_student(), [("1", "Ann", 7.0), ("2", "Bob", 4.0)])

    def test_failed(self) -> None:
        self.assertEqual([grade.name for grade in self.repository.failed()], ["Bob"])

    def test_resit_removes_student_from_failed(self) -> None:
        self.assertEqual(self.repository.update_grade("2", "Python", 6.5), 1)
        self.assertEqual(self.repository.failed(), [])

    def test_course_overview(self) -> None:
        self.assertEqual(self.repository.course_overview(),
                         {"Python": {"count": 2, "passed": 1}, "SQL": {"count": 1, "passed": 1}})


def main() -> None:
    grades, invalid_lines = read_grades(CSV_PATH)
    repository = GradeRepository(sqlite3.connect(":memory:"))
    added = repository.add_all(grades)
    print(f"Read {len(grades)} valid grades, added {added}, skipped lines {invalid_lines}")
    report = export_report(repository, REPORT_PATH)
    for student in report["averages"]:
        print(f"{student['student_number']} {student['name']:<8} {student['average']}")
    print(f"Failed: {[(grade['name'], grade['course'], grade['grade']) for grade in report['failed']]}")
    print(f"Courses: {report['courses']}")


if __name__ == "__main__":
    main()
    unittest.main(argv=["week16"], exit=False, verbosity=2)
