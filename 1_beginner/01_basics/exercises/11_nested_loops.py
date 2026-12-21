"""Exercise: Nested loops

Read lessons/11_nested_loops.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/01_basics/exercises/11_nested_loops.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/11_nested_loops.py.
"""

def times_table(n):
    """Return an n x n table as a list of lists: times_table(3) -> [[1,2,3],[2,4,6],[3,6,9]]."""
    pass  # write your code here


def triangle(n):
    """Return a list of rows of stars: triangle(3) -> ['*', '**', '***']."""
    pass  # write your code here


def pairs_that_sum_to(numbers, target):
    """Return every pair (a, b) with a before b in the list and a + b == target."""
    pass  # write your code here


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
    check("times_table", lambda: times_table(3), [[1, 2, 3], [2, 4, 6], [3, 6, 9]])
    check("triangle", lambda: triangle(3), ["*", "**", "***"])
    check("pairs_that_sum_to", lambda: pairs_that_sum_to([1, 4, 3, 2, 5], 6), [(1, 5), (4, 2)])
