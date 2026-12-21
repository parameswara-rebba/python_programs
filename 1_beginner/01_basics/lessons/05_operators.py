# Lesson: Operators
# Run it from the repo root:  python 1_beginner/01_basics/lessons/05_operators.py

"""Operators: arithmetic, comparison, logical and membership."""

a, b = 17, 5
print("a + b =", a + b)     # 22
print("a - b =", a - b)     # 12
print("a * b =", a * b)     # 85
print("a / b =", a / b)     # 3.4  (true division)
print("a // b =", a // b)   # 3    (floor division)
print("a % b =", a % b)     # 2    (remainder)
print("a ** 2 =", a ** 2)   # 289  (power)
print("2 + 3 * 4 =", 2 + 3 * 4, "but (2 + 3) * 4 =", (2 + 3) * 4)   # precedence

# Comparison operators give a bool
print(a > b, a < b, a == 17, a != 17, a >= 17, b <= 4)
print(1 < a < 20)           # comparisons can be chained

# Logical operators: and, or, not
sunny, warm = True, False
print("sunny and warm:", sunny and warm)
print("sunny or warm:", sunny or warm)
print("not warm:", not warm)

# Membership: in / not in
print("y" in "python", 3 in [1, 2, 3], "z" not in "abc")

# Identity: is (used mainly with None)
value = None
print(value is None)
