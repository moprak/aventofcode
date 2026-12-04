from aocd.models import Puzzle


puzzle = Puzzle(year=2026, day=3)
raw = puzzle.input_data

grid = set( i + j * 1j for i, row in enumerate(raw.splitlines()) for j, c in enumerate(row) if c == '#')

p1 = 0
p2 = 0

for a in grid:
    for b in grid:
        d = b - a
        if d.real > 0 and d.imag >= 0 and a + 1j * d in grid and b + 1j * d in grid:
            p2 += 1
            if d.imag == 0:
                p1 += 1

print(p1)
print(p2)
