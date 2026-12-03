import sys
from itertools import permutations

txt = sys.stdin.read()

grid = txt.strip().split("\n")

hashes = []
for r in range(len(grid)):
    for c in range(len(grid[0])):
        if grid[r][c] == "#":
            hashes.append((r, c))

ans = 0
for a, b in permutations(hashes, 2):
    dr = a[0] - b[0]
    dc = b[1] - a[1]

    c = (a[0] + dc, a[1] + dr)
    d = (b[0] + dc, b[1] + dr)

    if (
        0 <= c[0] < len(grid)
        and 0 <= c[1] < len(grid[0])
        and 0 <= d[0] < len(grid)
        and 0 <= d[1] < len(grid[0])
        and grid[c[0]][c[1]] == "#"
        and grid[d[0]][d[1]] == "#"
    ):
        ans += 1


print(ans // 4)
