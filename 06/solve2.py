import sys
from collections import defaultdict

txt = sys.stdin.read().strip()

adj = defaultdict(set)

for line in txt.split("\n"):
    l, r = line.split("-")
    for other in map(int, r.split(",")):
        adj[int(l)].add(other)
        adj[other].add(int(l))


corner = next(node for node in adj if len(adj[node]) == 2)
edges = []
seen = set()

q = [next(node for node in adj[corner] if len(adj[node]) == 3)]
while q:
    x = q.pop()
    if x in seen:
        continue
    seen.add(x)
    edges.append(x)

    for other in adj[x]:
        if len(adj[other]) == 3:
            q.append(other)


row = (
    [corner]
    + edges
    + list({node for x in edges for node in adj[x] if len(adj[node]) == 2} - {corner})
)
seen = set(row)

grid = [row]

while True:
    next_row = []
    for i, elt in enumerate(grid[-1]):
        for other in adj[elt]:
            if other not in seen:
                next_row.append(other)
                seen.add(other)
    if not next_row:
        break
    grid.append(next_row)

grid = list(zip(*grid))
grid = [row[::-1] for row in grid]
grid = grid[::-1]

for row in grid:
    for col in row:
        print(f"{col:04} ", end="")
    print()

a = next((i, j) for i, row in enumerate(grid) for j, col in enumerate(row) if col == 1)
b = next((i, j) for i, row in enumerate(grid) for j, col in enumerate(row) if col == 2)
c = next((i, j) for i, row in enumerate(grid) for j, col in enumerate(row) if col == 3)
x = next(
    (i, j) for i, row in enumerate(grid) for j, col in enumerate(row) if col == 2026
)


print(a[0] + 47 - a[0], a[1] + 30 - a[1])
print(b[0] + 47 - a[0], b[1] + 30 - a[1])
print(c[0] + 47 - a[0], c[1] + 30 - a[1])
print(x[0] + 47 - a[0], x[1] + 30 - a[1])
