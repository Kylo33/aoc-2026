import sys

txt = sys.stdin.read()
ans = 0
for line in txt.strip().split("\n"):
    s = line.strip()
    for cnt in range(1, len(s) + 1):
        f = True
        for i in range(cnt):
            pos_set = set()
            for j in range(i, len(s), cnt):
                pos_set.add(s[j])
            pos_set.discard("?")
            if len(pos_set) > 1:
                f = False
        if f:
            ans += cnt
            break

print(ans)
