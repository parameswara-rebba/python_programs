# Lesson: The collections module
# Run it from the repo root:  python 1_beginner/03_collections/lessons/10_collections_module.py

"""The collections module adds extra-useful containers: Counter, defaultdict, deque, namedtuple."""

from collections import Counter, defaultdict, deque, namedtuple

words = "the cat and the hat and the bat".split()
counts = Counter(words)                 # counts things for you
print(counts)
print(counts["the"], counts["dog"])     # missing items count as 0
print(counts.most_common(2))            # [('the', 3), ('and', 2)]

by_letter = defaultdict(list)           # missing keys get a default value automatically
for w in words:
    by_letter[w[0]].append(w)
print(dict(by_letter))

queue = deque(["a", "b", "c"])          # fast adding/removing at BOTH ends
queue.append("d")
queue.appendleft("z")
print(queue.popleft(), queue.pop(), queue)

Point = namedtuple("Point", ["x", "y"])  # a tuple with named fields
p = Point(3, 4)
print(p.x, p.y, p)
