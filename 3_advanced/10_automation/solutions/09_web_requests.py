"""Solution: Web requests

Try exercises/09_web_requests.py yourself before reading this.
"""

import json
from urllib.parse import parse_qs, urlencode, urlparse


def build_url(base, **params):
    """Return base + '?' + the encoded params, e.g. ('https://x.com/s', q='a b') -> 'https://x.com/s?q=a+b'."""
    return base + "?" + urlencode(params)


def query_value(url, key):
    """Return the value of key in the url's query string, or None. Hint: urlparse + parse_qs."""
    values = parse_qs(urlparse(url).query).get(key)
    return values[0] if values else None


def top_titles(response_text, min_stars):
    """response_text is JSON like {"results": [{"title": ..., "stars": ...}]}.
    Return the titles with at least min_stars stars."""
    data = json.loads(response_text)
    return [r["title"] for r in data["results"] if r["stars"] >= min_stars]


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
