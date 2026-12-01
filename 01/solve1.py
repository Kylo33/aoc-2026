import sys
from collections import Counter

txt = sys.stdin.read()

nums = list(map(int, txt.split()))
cnt = Counter(nums)

pairs = [(cnt[i], i) for i in cnt]
pairs.sort()
pairs.reverse()

print(pairs[:3])
