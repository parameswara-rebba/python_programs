"""Solution: Checking strings

Try exercises/06_checking_strings.py yourself before reading this.
"""

def is_valid_pin(pin):
    """A valid PIN is exactly 4 characters and all digits."""
    return len(pin) == 4 and pin.isdigit()


def is_image(filename):
    """Return True if filename ends with .png, .jpg or .gif (ignore upper/lower case)."""
    return filename.lower().endswith((".png", ".jpg", ".gif"))


def same_ignoring_case(a, b):
    """Return True if a and b are equal when case is ignored."""
    return a.lower() == b.lower()


def is_strong_password(pw):
    """At least 8 characters, contains a digit, an upper case and a lower case letter."""
    has_digit = any(ch.isdigit() for ch in pw)
    has_upper = any(ch.isupper() for ch in pw)
    has_lower = any(ch.islower() for ch in pw)
    return len(pw) >= 8 and has_digit and has_upper and has_lower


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
    check("is_valid_pin 1234", lambda: is_valid_pin("1234"), True)
    check("is_valid_pin 12a4", lambda: is_valid_pin("12a4"), False)
    check("is_image", lambda: is_image("Photo.JPG"), True)
    check("is_image txt", lambda: is_image("notes.txt"), False)
    check("same_ignoring_case", lambda: same_ignoring_case("PyThOn", "python"), True)
    check("is_strong_password weak", lambda: is_strong_password("password"), False)
    check("is_strong_password strong", lambda: is_strong_password("Secr3tPass"), True)
