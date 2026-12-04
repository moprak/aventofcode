from collections import Counter

from aocd.models import Puzzle
from utils import prod


puzzle = Puzzle(year=2026, day=1)
raw = puzzle.input_data
data = raw.splitlines()
c = Counter(data)
print(prod(int(i) for i,_ in c.most_common()[:3]))
print(prod(int(i) for i,_ in c.most_common()[-3:]))
