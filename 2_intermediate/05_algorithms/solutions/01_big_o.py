"""Solution: Big-O

Try exercises/01_big_o.py yourself before reading this.
"""

def count_steps_linear(n):
    """Count how many times a single loop over range(n) runs. Return the count."""
    steps = 0
    for _ in range(n):
        steps += 1
    return steps


def count_steps_nested(n):
    """Count how many times the inner body of two nested loops over range(n) runs."""
    steps = 0
    for _ in range(n):
        for _ in range(n):
            steps += 1
    return steps


def count_halvings(n):
    """Count how many times you can halve n (with // 2) before it reaches 1. This is about log2(n)."""
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


def big_o_of(name):
    """Return the Big-O (as a string) for: 'list index', 'loop', 'nested loop', 'binary search'.
    Choose from 'O(1)', 'O(log n)', 'O(n)', 'O(n^2)'."""
    return {"list index": "O(1)", "loop": "O(n)", "nested loop": "O(n^2)", "binary search": "O(log n)"}[name]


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
    check("count_steps_linear", lambda: count_steps_linear(100), 100)
    check("count_steps_nested", lambda: count_steps_nested(100), 10000)
    check("count_halvings", lambda: count_halvings(1024), 10)
    check("big_o nested loop", lambda: big_o_of("nested loop"), "O(n^2)")
    check("big_o binary search", lambda: big_o_of("binary search"), "O(log n)")
