import re
import sys
from collections import defaultdict

txt = sys.stdin.read()

adj = defaultdict(list)
instruction = {}
indegree = defaultdict(int)
for line in txt.split("\n"):
    if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
        instruction[m.group(1)] = line
        indegree[m.group(1)] = 0
    elif m := re.fullmatch(r"([A-Z]+) is ([+\-]\d+),([+\-]\d+) from ([A-Z]+)", line):
        instruction[m.group(1)] = line
        adj[m.group(4)].append(m.group(1))
        indegree[m.group(1)] += 1
    elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        instruction[m.group(1)] = line
        adj[m.group(2)].append(m.group(1))
        adj[m.group(3)].append(m.group(1))
        indegree[m.group(1)] += 2


pos = {}
q = [node for node in indegree if indegree[node] == 0]
while q:
    x = q.pop()
    line = instruction[x]
    if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
        pos[x] = (int(m.group(2)), int(m.group(3)))
    elif m := re.fullmatch(
        r"([A-Z]+) is ([+\-]\d+),([+\-]\d+) from ([A-Z]+)", line
    ):
        pos[x] = (
            pos[m.group(4)][0] + int(m.group(2)),
            pos[m.group(4)][1] + int(m.group(3)),
        )
    elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        pos[x] = (
            (pos[m.group(2)][0] + pos[m.group(3)][0]) // 2,
            (pos[m.group(2)][1] + pos[m.group(3)][1]) // 2,
        )

    for other in adj[x]:
        indegree[other] -= 1
        if indegree[other] == 0:
            q.append(other)

print(",".join(map(str, pos["SHOVEL"])))

# for line in txt.split("\n"):
#     if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
#         print(m.group(1), m.group(2), m.group(3))
#     elif m := re.fullmatch(r"([A-Z]+) is ([+\-]\d+),([+\-]\d+) from ([A-Z]+)", line):
#         print(m.group(1), m.group(2), m.group(3), m.group(4))
#     elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
#         print(m.group(1), m.group(2), m.group(3))
