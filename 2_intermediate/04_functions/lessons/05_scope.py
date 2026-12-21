# Lesson: Scope
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/05_scope.py

"""Scope: where a name can be seen. Names made inside a function are local to it."""

message = "global"                  # global: defined at the top level of the file


def show():
    message = "local"               # a NEW local variable; the global one is untouched
    print("inside:", message)


show()
print("outside:", message)


def read_global():
    print("reading:", message)      # reading a global is fine


read_global()

counter = 0


def increment():
    global counter                  # needed to CHANGE a global (use sparingly)
    counter += 1


increment()
increment()
print("counter:", counter)


def outer():
    count = 0

    def inner():
        nonlocal count              # change a variable of the enclosing function
        count += 1

    inner()
    inner()
    return count


print("outer:", outer())

# Better than globals: pass values in as parameters and return results.
