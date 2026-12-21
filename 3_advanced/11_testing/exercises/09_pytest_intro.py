"""Exercise: pytest intro

Read lessons/09_pytest_intro.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/11_testing/exercises/09_pytest_intro.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/09_pytest_intro.py.
"""

def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


# Write pytest-style test functions (plain functions named test_..., using assert) for fizzbuzz:
# a number divisible by 3, by 5, by 15, and by none of them.
pass  # write your code here


def collect_and_run(implementation):
    """Find every test_ function in this file, run it against implementation, return (count, failures)."""
    global fizzbuzz
    real = fizzbuzz
    fizzbuzz = implementation
    tests = [f for name, f in globals().items() if name.startswith("test_") and callable(f)]
    failures = 0
    try:
        for test in tests:
            try:
                test()
            except AssertionError:
                failures += 1
    finally:
        fizzbuzz = real
    return len(tests), failures


def broken(n):
    return "Fizz" if n % 3 == 0 else str(n)     # forgot Buzz and FizzBuzz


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
    check("you wrote at least 4 tests", lambda: collect_and_run(fizzbuzz)[0] >= 4, True)
    check("they pass on the real function", lambda: collect_and_run(fizzbuzz)[1], 0)
    check("they catch a broken fizzbuzz", lambda: collect_and_run(broken)[1] > 0, True)
