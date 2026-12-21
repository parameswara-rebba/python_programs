"""Solution: Dates and times

Try exercises/07_dates_and_times.py yourself before reading this.
"""

from datetime import date, datetime, timedelta


def age_on(birth_text, on_text):
    """Both dates are 'YYYY-MM-DD'. Return the age in whole years on the second date."""
    b = date.fromisoformat(birth_text)
    d = date.fromisoformat(on_text)
    return d.year - b.year - ((d.month, d.day) < (b.month, b.day))


def add_working_days(start_text, days):
    """Return the date (as 'YYYY-MM-DD') that is `days` working days (Mon-Fri) after start."""
    d = date.fromisoformat(start_text)
    while days > 0:
        d += timedelta(days=1)
        if d.weekday() < 5:
            days -= 1
    return d.isoformat()


def hours_between(start_text, end_text):
    """Times like '2026-12-21 09:00'. Return the hours between them as a float."""
    fmt = "%Y-%m-%d %H:%M"
    delta = datetime.strptime(end_text, fmt) - datetime.strptime(start_text, fmt)
    return delta.total_seconds() / 3600


def pretty(date_text):
    """'2026-12-21' -> 'Monday 21 December 2026'."""
    return date.fromisoformat(date_text).strftime("%A %d %B %Y")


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
