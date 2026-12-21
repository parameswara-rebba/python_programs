"""Exercise: Split and join

Read lessons/04_split_and_join.py first. Replace each `pass` with your own code, then run:
    python 1_beginner/02_strings/exercises/04_split_and_join.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/04_split_and_join.py.
"""

def word_count(sentence):
    """Return the number of words in sentence."""
    pass  # write your code here


def reverse_words(sentence):
    """Return the words in reverse order: 'I love tea' -> 'tea love I'."""
    pass  # write your code here


def to_snake_case(text):
    """'Total Price Today' -> 'total_price_today'."""
    pass  # write your code here


def parse_date(date_text):
    """'21/12/2026' -> (21, 12, 2026) as ints."""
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
    check("word_count", lambda: word_count("one two  three"), 3)
    check("reverse_words", lambda: reverse_words("I love tea"), "tea love I")
    check("to_snake_case", lambda: to_snake_case("Total Price Today"), "total_price_today")
    check("parse_date", lambda: parse_date("21/12/2026"), (21, 12, 2026))
