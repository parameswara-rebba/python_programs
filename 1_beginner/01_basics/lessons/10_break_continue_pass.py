# Lesson: break, continue and pass
# Run it from the repo root:  python 1_beginner/01_basics/lessons/10_break_continue_pass.py

"""break leaves a loop early, continue skips to the next round, pass does nothing (a placeholder)."""

for n in range(1, 10):
    if n == 5:
        print("found 5, stopping")
        break                   # leave the loop completely
    print(n)

for n in range(1, 8):
    if n % 2 == 0:
        continue                # skip the rest of this round
    print("odd:", n)

# A loop can have an else: it runs only if the loop did NOT break.
for n in [3, 7, 11]:
    if n % 2 == 0:
        print("found an even number")
        break
else:
    print("no even numbers found")

def not_written_yet():
    pass                        # a body is required; pass fills the gap

not_written_yet()
print("pass did nothing, as expected")
