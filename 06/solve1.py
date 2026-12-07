import sys
from collections import defaultdict

txt = sys.stdin.read().strip()

adj = defaultdict(set)

for line in txt.split("\n"):
    l, r = line.split("-")
    for other in map(int, r.split(",")):
        adj[int(l)].add(other)
        adj[other].add(int(l))

while len(adj) > 1:
    remove = {x for x in adj if len(adj[x]) < 4}
    for node in remove:
        del adj[node]

    for node in adj:
        adj[node] -= remove

print(list(adj)[0])
