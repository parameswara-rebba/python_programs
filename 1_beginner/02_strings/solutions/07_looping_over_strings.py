"""Solution: Looping over strings

Try exercises/07_looping_over_strings.py yourself before reading this.
"""

def count_vowels(text):
    """Return how many vowels (a, e, i, o, u, any case) are in text."""
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


def remove_digits(text):
    """Return text with every digit removed."""
    result = ""
    for ch in text:
        if not ch.isdigit():
            result += ch
    return result


def alternate_case(text):
    """Make characters at even positions upper case and odd positions lower case: 'python' -> 'PyThOn'."""
    result = ""
    for i, ch in enumerate(text):
        result += ch.upper() if i % 2 == 0 else ch.lower()
    return result


def compress(text):
    """Run-length encode: 'aaabcc' -> 'a3b1c2'."""
    if not text:
        return ""
    result = ""
    current, count = text[0], 0
    for ch in text:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current, count = ch, 1
    return result + current + str(count)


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
    check("count_vowels", lambda: count_vowels("Programming Is Fun"), 5)
    check("remove_digits", lambda: remove_digits("r2d2 c3po"), "rd cpo")
    check("alternate_case", lambda: alternate_case("python"), "PyThOn")
    check("compress", lambda: compress("aaabcc"), "a3b1c2")
