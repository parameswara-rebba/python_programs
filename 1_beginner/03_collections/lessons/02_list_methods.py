# Lesson: List methods
# Run it from the repo root:  python 1_beginner/03_collections/lessons/02_list_methods.py

"""List methods add, remove, find and sort items."""

tasks = ["wash", "cook"]
tasks.append("read")            # add to the end
tasks.insert(0, "wake up")      # add at a position
tasks.extend(["walk", "sleep"]) # add several
print(tasks)

tasks.remove("cook")            # remove the first matching value
last = tasks.pop()              # remove and return the last item
first = tasks.pop(0)            # remove and return item at index 0
print(tasks, "| popped:", last, first)

print(tasks.index("read"))      # where is it? (ValueError if missing)
print(["a", "b", "a"].count("a"))

nums = [5, 2, 9, 1]
nums.sort()                     # sorts in place, returns None
print(nums)
nums.sort(reverse=True)
print(nums)
nums.reverse()                  # reverse in place
print(nums)

words = ["banana", "Apple", "cherry"]
print(sorted(words))                    # sorted() returns a NEW list
print(sorted(words, key=str.lower))     # sort ignoring case
print(sorted(words, key=len))           # sort by length

nums.clear()
print(nums)                     # []
