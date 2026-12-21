"""Exercise: Args and kwargs

Read lessons/04_args_and_kwargs.py first. Replace each `pass` with your own code, then run:
    python 2_intermediate/04_functions/exercises/04_args_and_kwargs.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_args_and_kwargs.py.
"""

def average(*numbers):
    """Return the average of any number of arguments, or 0 if none are given."""
    pass  # write your code here


def longest(*words):
    """Return the longest word given (the first one if there is a tie)."""
    pass  # write your code here


def build_url(base, **params):
    """build_url('site.com', q='py', page=2) -> 'site.com?q=py&page=2'. No params -> just base."""
    pass  # write your code here


def call_with(func, values):
    """Call func with the items of the list values as separate arguments. Hint: *values."""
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
    check("average", lambda: average(2, 4, 6, 8), 5.0)
    check("average none", lambda: average(), 0)
    check("longest", lambda: longest("hi", "hello", "hey"), "hello")
    check("build_url", lambda: build_url("site.com", q="py", page=2), "site.com?q=py&page=2")
    check("build_url plain", lambda: build_url("site.com"), "site.com")
    check("call_with", lambda: call_with(max, [3, 9, 4]), 9)
