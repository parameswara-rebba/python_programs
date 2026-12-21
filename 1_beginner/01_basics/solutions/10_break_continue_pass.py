"""Solution: break, continue and pass

Try exercises/10_break_continue_pass.py yourself before reading this.
"""

def first_negative(numbers):
    """Return the first negative number in the list, or None if there is none. Use break or return."""
    for n in numbers:
        if n < 0:
            return n
    return None


def sum_skip_multiples_of_3(n):
    """Return the sum of 1..n, skipping numbers divisible by 3. Use continue."""
    total = 0
    for i in range(1, n + 1):
        if i % 3 == 0:
            continue
        total += i
    return total


def has_vowel(word):
    """Return True if word contains a vowel. Try a for/else loop."""
    for ch in word.lower():
        if ch in "aeiou":
            return True
    return False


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
    check("first_negative", lambda: first_negative([4, 0, -3, -8]), -3)
    check("first_negative none", lambda: first_negative([1, 2]), None)
    check("sum_skip_multiples_of_3", lambda: sum_skip_multiples_of_3(10), 37)
    check("has_vowel yes", lambda: has_vowel("rhythm and blues"), True)
    check("has_vowel no", lambda: has_vowel("rhythm"), False)
