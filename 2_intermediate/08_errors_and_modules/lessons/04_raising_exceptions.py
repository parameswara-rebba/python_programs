# Lesson: Raising exceptions
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/04_raising_exceptions.py

"""raise signals an error yourself, when your function gets input it cannot handle."""


def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be a whole number")
    if age < 0 or age > 150:
        raise ValueError(f"age {age} is out of range")
    return age


for value in [30, -5, "ten"]:
    try:
        print("ok:", set_age(value))
    except (ValueError, TypeError) as error:
        print(f"{type(error).__name__}: {error}")


def load_config(name):
    try:
        return {"debug": True}[name]
    except KeyError as error:
        # raise a clearer error, and keep the original as its cause ("from")
        raise LookupError(f"no setting called {name!r}") from error


try:
    load_config("colour")
except LookupError as e:
    print("LookupError:", e, "| caused by", repr(e.__cause__))

# assert checks something that should ALWAYS be true while developing
total = 10
assert total >= 0, "total can never be negative"
print("assert passed")
