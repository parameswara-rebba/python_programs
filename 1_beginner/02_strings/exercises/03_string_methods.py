"""Exercise: String methods

Read lessons/03_string_methods.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/03_string_methods.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/03_string_methods.py.
"""

def clean(text):
    """Remove spaces at both ends and make it lower case: '  HeLLo ' -> 'hello'."""
    pass  # write your code here


def shout(text):
    """Return text in upper case with '!' added at the end."""
    pass  # write your code here


def censor(text, bad_word):
    """Replace every bad_word in text with the same number of '*' characters."""
    pass  # write your code here


def position_of(text, word):
    """Return the index where word starts in text, or -1 if it is not there."""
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
    check("clean", lambda: clean("  HeLLo "), "hello")
    check("shout", lambda: shout("stop"), "STOP!")
    check("censor", lambda: censor("this darn bug, darn it", "darn"), "this **** bug, **** it")
    check("position_of", lambda: position_of("I love Python", "Python"), 7)
    check("position_of missing", lambda: position_of("I love Python", "Java"), -1)
