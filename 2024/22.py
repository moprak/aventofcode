import numpy as np
from aocd.models import Puzzle
from collections import Counter


puzzle = Puzzle(year=2024, day=22)
raw = puzzle.input_data
data = [ int(i) for i in raw.splitlines() ]

def steps(num, N = 2000):
    prices = np.empty(N+1, dtype=int)
    prices[0] = num
    for i in range(N):
        num = ((num <<  6)^(num))%(1<<24)
        num = ((num >>  5)^(num))%(1<<24)
        num = ((num << 11)^(num))%(1<<24)
        prices[i+1] = num
    return num, prices[1:]%10, np.diff(prices%10)

def score(prices, diffs):
    s = {}
    for i in range(len(diffs) - 3):
        d = tuple(diffs[i:i+4])
        if d not in s:
            s[d] = prices[i+3]
    return s

p1 = 0
bananas = Counter()
for num in data:
    final, ps, ds = steps(num)
    p1 += final
    bananas += score(ps,ds)
print(p1)
print(max(bananas.values()))
