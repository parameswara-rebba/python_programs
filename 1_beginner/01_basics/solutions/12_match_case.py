"""Solution: match / case

Try exercises/12_match_case.py yourself before reading this.
"""

def day_type(day):
    """Use match/case: 'Saturday' or 'Sunday' -> 'weekend', any other day -> 'weekday'."""
    match day:
        case "Saturday" | "Sunday":
            return "weekend"
        case _:
            return "weekday"


def calculator(a, op, b):
    """Use match/case on op ('+', '-', '*', '/') and return the result. Unknown op -> None."""
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b
        case _:
            return None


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
    check("day_type Sunday", lambda: day_type("Sunday"), "weekend")
    check("day_type Tuesday", lambda: day_type("Tuesday"), "weekday")
    check("calculator +", lambda: calculator(6, "+", 3), 9)
    check("calculator /", lambda: calculator(6, "/", 3), 2.0)
    check("calculator ?", lambda: calculator(6, "?", 3), None)
