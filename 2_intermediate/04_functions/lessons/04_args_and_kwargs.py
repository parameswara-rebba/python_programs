# Lesson: Args and kwargs
# Run it from the repo root:  python 2_intermediate/04_functions/lessons/04_args_and_kwargs.py

"""*args collects extra positional arguments into a tuple; **kwargs collects extra named ones into a dict."""


def total(*numbers):
    print("numbers is", numbers)
    return sum(numbers)


print(total(1, 2, 3))
print(total())


def profile(name, **details):
    print("details is", details)
    lines = [f"{key}: {value}" for key, value in details.items()]
    return name + " (" + ", ".join(lines) + ")"


print(profile("Ada", born=1815, job="mathematician"))


def everything(a, *args, flag=False, **kwargs):
    return a, args, flag, kwargs


print(everything(1, 2, 3, flag=True, x=9))

# The * and ** also work the other way round: unpack when CALLING
nums = [4, 5, 6]
print(total(*nums))                     # same as total(4, 5, 6)
options = {"born": 1906, "job": "admiral"}
print(profile("Grace", **options))
