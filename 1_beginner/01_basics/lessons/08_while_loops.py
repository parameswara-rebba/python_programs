# Lesson: While loops
# Run it from the repo root:  python 1_beginner/01_basics/lessons/08_while_loops.py

"""A while loop repeats its block as long as its condition is True."""

count = 1
while count <= 5:
    print("count is", count)
    count += 1                  # without this the loop would never stop!

# Count down
n = 3
while n > 0:
    print(n, "...")
    n -= 1
print("Lift off!")

# Loop until something happens: how many times can we halve 100 before it is below 1?
value, steps = 100, 0
while value >= 1:
    value /= 2
    steps += 1
print("Halved", steps, "times")

# while True + break: common for "keep asking until the answer is valid"
answers = ["maybe", "", "yes"]     # pretend these are typed by the user
while True:
    answer = answers.pop(0)
    if answer in ("yes", "no"):
        break
    print("Please answer yes or no, not", repr(answer))
print("Got:", answer)
