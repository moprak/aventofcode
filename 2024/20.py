from aocd.models import Puzzle
import networkx as nx
from itertools import combinations

puzzle = Puzzle(year=2024, day=20)
raw = puzzle.input_data
data = raw.splitlines()
grid = {i+j*1j: c for i,r in enumerate(raw.splitlines())
                  for j,c in enumerate(r) if c !='#' }

start = next(x for x in grid if grid[x] == 'S')

G = nx.Graph()
for x in grid:
    for dx in [1, 1j, -1j, -1]:
        if x + dx in grid:
            G.add_edge(x, x+dx)
dist = nx.single_source_dijkstra_path_length(G, start)

p1, p2 = 0, 0
for x,y in combinations(dist.keys(), 2):
    dx = abs(x.real - y.real) + abs(x.imag - y.imag)
    time_saved = dist[y] - dist[x] - dx
    p1 += time_saved >= 100 and dx <= 2
    p2 += time_saved >= 100 and dx <= 20
print(p1,p2)
