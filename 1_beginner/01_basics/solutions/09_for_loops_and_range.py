"""Solution: For loops and range

Try exercises/09_for_loops_and_range.py yourself before reading this.
"""

def sum_of_evens(n):
    """Return the sum of all even numbers from 0 to n (including n)."""
    total = 0
    for number in range(0, n + 1, 2):
        total += number
    return total


def countdown(n):
    """Return a list counting down from n to 1, e.g. 3 -> [3, 2, 1]."""
    result = []
    for number in range(n, 0, -1):
        result.append(number)
    return result


def count_letter(text, letter):
    """Return how many times letter appears in text, using a for loop."""
    count = 0
    for ch in text:
        if ch == letter:
            count += 1
    return count


def numbered(items):
    """Return ['1. a', '2. b', ...] for the items. Hint: enumerate(items, start=1)."""
    result = []
    for i, item in enumerate(items, start=1):
        result.append(f"{i}. {item}")
    return result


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
    check("sum_of_evens", lambda: sum_of_evens(10), 30)
    check("countdown", lambda: countdown(3), [3, 2, 1])
    check("count_letter", lambda: count_letter("mississippi", "s"), 4)
    check("numbered", lambda: numbered(["tea", "milk"]), ["1. tea", "2. milk"])
