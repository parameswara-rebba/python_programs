"""Solution: Nested loops

Try exercises/11_nested_loops.py yourself before reading this.
"""

def times_table(n):
    """Return an n x n table as a list of lists: times_table(3) -> [[1,2,3],[2,4,6],[3,6,9]]."""
    table = []
    for row in range(1, n + 1):
        line = []
        for col in range(1, n + 1):
            line.append(row * col)
        table.append(line)
    return table


def triangle(n):
    """Return a list of rows of stars: triangle(3) -> ['*', '**', '***']."""
    rows = []
    for i in range(1, n + 1):
        rows.append("*" * i)
    return rows


def pairs_that_sum_to(numbers, target):
    """Return every pair (a, b) with a before b in the list and a + b == target."""
    pairs = []
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i], numbers[j]))
    return pairs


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
