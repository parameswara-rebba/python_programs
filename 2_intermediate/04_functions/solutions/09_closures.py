"""Solution: Closures

Try exercises/09_closures.py yourself before reading this.
"""

def make_power(exponent):
    """Return a function that raises its argument to exponent."""
    def power(base):
        return base ** exponent
    return power


def make_accumulator():
    """Return a function add(n) that keeps a running total and returns it after each call."""
    total = 0

    def add(n):
        nonlocal total
        total += n
        return total

    return add


def make_limiter(limit):
    """Return a function that returns True for its first `limit` calls and False after that."""
    calls = 0

    def allowed():
        nonlocal calls
        calls += 1
        return calls <= limit

    return allowed


def use_accumulator():
    acc = make_accumulator()
    return [acc(5), acc(10), acc(-3)]


def use_limiter():
    ok = make_limiter(2)
    return [ok(), ok(), ok()]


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
    check("make_power", lambda: make_power(3)(2), 8)
    check("make_accumulator", use_accumulator, [5, 15, 12])
    check("make_limiter", use_limiter, [True, True, False])
