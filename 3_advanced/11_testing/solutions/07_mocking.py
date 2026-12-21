"""Solution: Mocking

Try exercises/07_mocking.py yourself before reading this.
"""

import unittest
from datetime import date
from unittest import mock


def today():
    return date.today()


def greeting():
    """'Happy New Year!' on 1 January, otherwise 'Hello!'."""
    d = today()
    return "Happy New Year!" if (d.month, d.day) == (1, 1) else "Hello!"


def send_welcome(mailer, user):
    mailer.send(to=user, subject="Welcome!")
    return True


class GreetingTests(unittest.TestCase):
    """Use mock.patch(__name__ + ".today", return_value=date(...)) to test both greetings,
    and a mock.Mock() mailer to check send_welcome calls mailer.send(to=..., subject='Welcome!')."""
    def test_new_year(self):
        with mock.patch(__name__ + ".today", return_value=date(2027, 1, 1)):
            self.assertEqual(greeting(), "Happy New Year!")

    def test_normal_day(self):
        with mock.patch(__name__ + ".today", return_value=date(2026, 12, 21)):
            self.assertEqual(greeting(), "Hello!")

    def test_send_welcome(self):
        mailer = mock.Mock()
        send_welcome(mailer, "ada@example.com")
        mailer.send.assert_called_once_with(to="ada@example.com", subject="Welcome!")

def run_tests(case, replace=None):
    """Run a TestCase and return (tests run, problems). replace={"name": func} swaps a function first."""
    import unittest
    saved = {}
    for name, func in (replace or {}).items():
        saved[name] = globals()[name]
        globals()[name] = func
    try:
        result = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)
        return result.testsRun, len(result.failures) + len(result.errors)
    finally:
        globals().update(saved)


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
    check("you wrote at least 3 tests", lambda: run_tests(GreetingTests)[0] >= 3, True)
    check("they pass", lambda: run_tests(GreetingTests)[1], 0)
    check("they catch a greeting that ignores the date", lambda: run_tests(GreetingTests, {"greeting": lambda: "Hello!"})[1] > 0, True)
