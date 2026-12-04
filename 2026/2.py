from aocd.models import Puzzle


puzzle = Puzzle(year=2026, day=2)
inst = puzzle.input_data
def score(inst):
    key = 'roygbv'
    curr = 'r'
    dist = 0
    for c in inst:
        dist += ( (key.index(c) - key.index(curr))%6 or 6)
        curr = c
    return dist

print(score(inst))
opt_key = 'oygbvr'
max_inst = ''.join(sorted(inst, key=opt_key.index, reverse = True))
print(score(max_inst))
