import numpy as np
from aocd.models import Puzzle

puzzle = Puzzle(year=2024, day=25)
raw = puzzle.input_data
data = raw.replace(".", "0").replace("#", "1").split("\n\n")
locks, keys = [], []
for d in data:
    if d[0] == "1":
        locks.append(
            np.array([[int(c) for c in r] for r in d.splitlines()]).sum(axis=0) - 1
        )
    else:
        keys.append(
            np.array([[int(c) for c in r] for r in d.splitlines()]).sum(axis=0) - 1
        )

p1 = 0
for lock in locks:
    for key in keys:
        if all(key + lock <= 5):
            p1 += 1
print(p1)
