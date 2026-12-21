"""Exercise: Recursion

Read lessons/08_recursion.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/08_recursion.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/08_recursion.py.
"""

def sum_to(n):
    """Return 1 + 2 + ... + n recursively. sum_to(0) is 0."""
    pass  # write your code here


def reverse_string(text):
    """Return text reversed, recursively (no slicing with [::-1])."""
    pass  # write your code here


def count_down_list(n):
    """Return [n, n-1, ..., 1] recursively. count_down_list(0) is []."""
    pass  # write your code here


def fib(n):
    """Return the n-th Fibonacci number: fib(0)=0, fib(1)=1, fib(n)=fib(n-1)+fib(n-2)."""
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
    check("sum_to", lambda: sum_to(10), 55)
    check("reverse_string", lambda: reverse_string("abc"), "cba")
    check("count_down_list", lambda: count_down_list(4), [4, 3, 2, 1])
    check("fib(10)", lambda: fib(10), 55)
