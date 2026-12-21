# Lesson: Functools and itertools
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/07_functools_and_itertools.py

"""functools and itertools: ready-made tools for working with functions and iterators."""

import functools
import itertools
import operator

# functools
print(functools.reduce(operator.mul, [1, 2, 3, 4]))     # combine all items: 24
power_of_two = functools.partial(pow, 2)                 # fix some arguments in advance
print(power_of_two(10))                                  # 2 ** 10


@functools.cache                                         # remember results (Python 3.9+)
def slow_square(n):
    print(f"  computing {n}...")
    return n * n


print(slow_square(4), slow_square(4))                    # computed only once

# itertools
print(list(itertools.chain([1, 2], [3], [4, 5])))        # join iterables
print(list(itertools.islice(itertools.count(10, 5), 4)))  # 10 15 20 25 from an endless counter
print(list(itertools.accumulate([1, 2, 3, 4])))          # running totals
print(list(itertools.combinations("ABC", 2)))            # pairs, order does not matter
print(list(itertools.permutations("AB")))                # orderings
print(list(itertools.product([0, 1], repeat=2)))         # every combination of choices
for key, group in itertools.groupby("aaabbc"):          # group neighbouring equal items
    print(key, len(list(group)))
print(list(itertools.zip_longest([1, 2, 3], "ab", fillvalue="-")))
