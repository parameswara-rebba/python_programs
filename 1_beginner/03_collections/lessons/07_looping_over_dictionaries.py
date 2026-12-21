# Lesson: Looping over dictionaries
# Run it from the repo root:  python 1_beginner/03_collections/lessons/07_looping_over_dictionaries.py

"""Loop over a dict's keys, values or (key, value) pairs. Plus a few more dict methods."""

stock = {"apples": 5, "pears": 0, "plums": 12}

for fruit in stock:                         # keys
    print(fruit)
for count in stock.values():                # values
    print(count)
for fruit, count in stock.items():          # both
    print(f"{fruit}: {count}")

print(list(stock.keys()))
print(sum(stock.values()), "fruits in total")

in_stock = {f: n for f, n in stock.items() if n > 0}
print(in_stock)

# Sort by value
for fruit, count in sorted(stock.items(), key=lambda pair: pair[1], reverse=True):
    print(fruit, count)

stock.update({"pears": 7, "kiwis": 3})      # add or change several at once
print(stock)
removed = stock.pop("plums")                # remove and return
print("removed", removed, stock)
stock.setdefault("figs", 0)                 # add only if missing
print(stock)
