# Lesson: String formatting
# Run it from the repo root:  python 1_beginner/02_strings/lessons/05_string_formatting.py

"""Three ways to build strings from values. f-strings are the modern choice."""

name, score, total = "Ada", 47, 50

print(f"{name} scored {score}/{total}")                     # f-string (use this)
print("{} scored {}/{}".format(name, score, total))         # str.format
print("%s scored %d/%d" % (name, score, total))             # old % style (you will see it in old code)

pct = score / total
print(f"Percentage: {pct:.1%}")         # 94.0%
print(f"Two decimals: {pct:.2f}")       # 0.94
print(f"Width 8: [{score:8}]")          # numbers right-align by default
print(f"Zero padded: {score:05}")       # 00047
print(f"Big number: {1234567:,}")       # 1,234,567
print(f"Expressions work: {score * 2}, {name.upper()}")

rows = [("Apple", 1.5), ("Banana", 0.25), ("Cherry", 12)]
for item, price in rows:                # a neat table
    print(f"{item:<10}{price:>8.2f}")
