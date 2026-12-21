# Lesson: Nested collections
# Run it from the repo root:  python 1_beginner/03_collections/lessons/09_nested_collections.py

"""Collections inside collections model real data: a list of dicts, a dict of lists, a grid."""

students = [
    {"name": "Ana", "marks": [80, 92, 75]},
    {"name": "Ben", "marks": [60, 70, 65]},
]
for s in students:
    avg = sum(s["marks"]) / len(s["marks"])
    print(f"{s['name']}: average {avg:.1f}")

print(students[1]["marks"][0])          # Ben's first mark: 60
students[0]["marks"].append(100)        # change a nested list
print(students[0])

grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1][2])                       # row 1, column 2: 6
for row in grid:
    print(" ".join(str(n) for n in row))

columns = [list(col) for col in zip(*grid)]   # turn rows into columns
print(columns)

courses = {"python": ["Ana", "Ben"], "sql": ["Ben"]}
courses["sql"].append("Cy")
print(courses)
