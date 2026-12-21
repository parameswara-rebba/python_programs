"""Exercise: Dates and times

Read lessons/07_dates_and_times.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/07_dates_and_times.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/07_dates_and_times.py.
"""

from datetime import date, datetime, timedelta


def age_on(birth_text, on_text):
    """Both dates are 'YYYY-MM-DD'. Return the age in whole years on the second date."""
    pass  # write your code here


def add_working_days(start_text, days):
    """Return the date (as 'YYYY-MM-DD') that is `days` working days (Mon-Fri) after start."""
    pass  # write your code here


def hours_between(start_text, end_text):
    """Times like '2026-12-21 09:00'. Return the hours between them as a float."""
    pass  # write your code here


def pretty(date_text):
    """'2026-12-21' -> 'Monday 21 December 2026'."""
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
    check("age_on before birthday", lambda: age_on("2000-12-25", "2026-12-21"), 25)
    check("age_on after birthday", lambda: age_on("2000-01-01", "2026-12-21"), 26)
    check("add_working_days", lambda: add_working_days("2026-12-24", 2), "2026-12-28")
    check("hours_between", lambda: hours_between("2026-12-21 09:00", "2026-12-21 17:30"), 8.5)
    check("pretty", lambda: pretty("2026-12-21"), "Monday 21 December 2026")
