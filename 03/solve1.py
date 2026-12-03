import sys

txt = sys.stdin.read()

grid = txt.strip().split("\n")

ans = 0
for r in range(len(grid)):
    for c in range(len(grid[0])):
        for s in range(1, len(grid[0])):
            if r + s < len(grid) and c + s < len(grid[0]):
                if grid[r][c] == '#' and grid[r + s][c] == '#' and grid[r + s][c + s] == '#' and grid[r][c + s] == '#':
                    ans += 1

print(ans)
