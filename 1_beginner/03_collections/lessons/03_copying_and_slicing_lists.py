# Lesson: Copying and slicing lists
# Run it from the repo root:  python 1_beginner/03_collections/lessons/03_copying_and_slicing_lists.py

"""Slicing works on lists too. Be careful: = does NOT copy a list, it gives it a second name."""

nums = [10, 20, 30, 40, 50]
print(nums[1:3], nums[:2], nums[-2:], nums[::-1])

a = [1, 2, 3]
b = a               # b is the SAME list as a
b.append(4)
print("a:", a)      # a changed too: [1, 2, 3, 4]

c = a.copy()        # a real copy (also: a[:] or list(a))
c.append(5)
print("a:", a, "c:", c)

# Slices can replace parts of a list
nums[1:3] = [21, 31]
print(nums)
del nums[0]         # delete by index
print(nums)

# Nested lists need a deep copy to be fully independent
import copy
grid = [[1, 2], [3, 4]]
shallow = grid.copy()
deep = copy.deepcopy(grid)
grid[0][0] = 99
print("shallow:", shallow, "deep:", deep)
