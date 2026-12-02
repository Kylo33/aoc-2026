import sys

txt = sys.stdin.read().strip()

def to_int(c):
    if c == "r":
        return 0
    if c == "o":
        return 1
    if c == "y":
        return 2
    if c == "g":
        return 3
    if c == "b":
        return 4
    if c == "v":
        return 5

nums = list(map(to_int, txt))

pos = 0
ans = 0
for num in nums:
    ans += 1
    pos = (pos + 1) % 6
    while pos != num:
        ans += 1
        pos = (pos + 1) % 6

print(ans)
