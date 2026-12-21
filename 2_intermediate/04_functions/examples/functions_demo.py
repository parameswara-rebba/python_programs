"""Functions: parameters, default values, *args/**kwargs, return values, lambdas and closures."""


def area(width, height=1):
    """A default value is used when the caller leaves the argument out."""
    return width * height


def average(*numbers):
    """*numbers collects any number of positional arguments into a tuple."""
    return sum(numbers) / len(numbers) if numbers else 0


def describe(**details):
    """**details collects keyword arguments into a dict."""
    return ", ".join(f"{key}={value}" for key, value in details.items())


def make_counter():
    """A closure: the inner function remembers `count` between calls."""
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


if __name__ == "__main__":
    print("area(3, 4) =", area(3, 4))
    print("area(5) =", area(5))
    print("average(2, 4, 9) =", average(2, 4, 9))
    print("describe(name='Ada', age=36) ->", describe(name="Ada", age=36))
    square = lambda x: x * x  # a small anonymous function
    print("list(map(square, [1, 2, 3])) =", list(map(square, [1, 2, 3])))
    tick = make_counter()
    print("counter calls:", tick(), tick(), tick())
