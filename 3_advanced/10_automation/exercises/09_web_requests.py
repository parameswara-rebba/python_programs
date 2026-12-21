"""Exercise: Web requests

Read lessons/09_web_requests.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/09_web_requests.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/09_web_requests.py.
"""

import json
from urllib.parse import parse_qs, urlencode, urlparse


def build_url(base, **params):
    """Return base + '?' + the encoded params, e.g. ('https://x.com/s', q='a b') -> 'https://x.com/s?q=a+b'."""
    pass  # write your code here


def query_value(url, key):
    """Return the value of key in the url's query string, or None. Hint: urlparse + parse_qs."""
    pass  # write your code here


def top_titles(response_text, min_stars):
    """response_text is JSON like {"results": [{"title": ..., "stars": ...}]}.
    Return the titles with at least min_stars stars."""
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
    check("build_url", lambda: build_url("https://x.com/s", q="a b", page=2), "https://x.com/s?q=a+b&page=2")
    check("query_value", lambda: query_value("https://x.com/s?q=python&page=3", "page"), "3")
    check("query_value missing", lambda: query_value("https://x.com/s?q=python", "page"), None)
    sample = '{"results": [{"title": "Intro", "stars": 5}, {"title": "Loops", "stars": 3}]}'
    check("top_titles", lambda: top_titles(sample, 4), ["Intro"])
