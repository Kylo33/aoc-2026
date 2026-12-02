import sys
from collections import Counter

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
cnt = Counter(nums)

nums = ([0] * cnt[0]) + ([5] * cnt[5]) + ([4] * cnt[4]) + ([3] * cnt[3]) + ([2] * cnt[2]) + ([1] * cnt[1])


pos = 0
ans = 0
for num in nums:
    ans += 1
    pos = (pos + 1) % 6
    while pos != num:
        ans += 1
        pos = (pos + 1) % 6

print(ans)
