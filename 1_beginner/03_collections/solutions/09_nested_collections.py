"""Solution: Nested collections

Try exercises/09_nested_collections.py yourself before reading this.
"""

def names_over(people, min_age):
    """people is a list of {'name': ..., 'age': ...}. Return names of people older than min_age."""
    return [p["name"] for p in people if p["age"] > min_age]


def row_sums(grid):
    """Return the sum of each row of a grid (list of lists)."""
    return [sum(row) for row in grid]


def column_sums(grid):
    """Return the sum of each column of a grid."""
    return [sum(col) for col in zip(*grid)]


def students_in(courses, course):
    """courses is a dict of course -> list of students. Return the sorted students of course, or [] if no such course."""
    return sorted(courses.get(course, []))


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    people = [{"name": "Ana", "age": 30}, {"name": "Ben", "age": 17}, {"name": "Cy", "age": 45}]
    check("names_over", lambda: names_over(people, 18), ["Ana", "Cy"])
    check("row_sums", lambda: row_sums([[1, 2, 3], [4, 5, 6]]), [6, 15])
    check("column_sums", lambda: column_sums([[1, 2, 3], [4, 5, 6]]), [5, 7, 9])
    check("students_in", lambda: students_in({"sql": ["Cy", "Ben"]}, "sql"), ["Ben", "Cy"])
    check("students_in missing", lambda: students_in({}, "art"), [])
