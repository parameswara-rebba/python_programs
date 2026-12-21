# Lesson: Default and keyword arguments
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/03_default_and_keyword_arguments.py

"""Parameters can have default values, and arguments can be given by name (keyword arguments)."""


def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"


print(greet("Ada"))                         # uses both defaults
print(greet("Ada", "Hi"))                   # positional
print(greet("Ada", punctuation="?"))        # skip one by naming the other
print(greet(greeting="Hey", name="Bo"))     # any order when named

# Watch out: never use a mutable value (like []) as a default.
def add_bad(item, items=[]):                # the SAME list is reused every call!
    items.append(item)
    return items

print(add_bad("a"), add_bad("b"))           # ['a', 'b'] ['a', 'b']  surprise!

def add_good(item, items=None):             # the safe pattern
    if items is None:
        items = []
    items.append(item)
    return items

print(add_good("a"), add_good("b"))         # ['a'] ['b']

def connect(host, *, port=80):              # after *, arguments MUST be named
    return f"{host}:{port}"

print(connect("example.com", port=8080))
