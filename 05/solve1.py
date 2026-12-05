import itertools
import sys

txt = sys.stdin.read()

def act(display, action):
    if action[0] == '*':
        return display * int(action[1:])
    if action[0] == '/':
        return display // int(action[1:])
    if len(action) == 1:
        return display * 10 + int(action)
    if action == "oct":
        return int(f"{int(display):o}")
    if action == "bksp":
        if display == 0:
            return 0
        if len(str(display)) == 1:
            return 0
        return int(str(display)[:-1])
    else:
        return int(str(display).replace(action[0], action[3]))

instructions = [x[1:-1] for x in txt.strip().split(" ")]
seen = {0}

for lst in [itertools.combinations_with_replacement(instructions, x) for x in range(4)]:
    for comb in lst:
        for perm in itertools.permutations(comb):
            val = 0
            for instruction in perm:
                val = act(val, instruction)
            seen.add(val)

print(sum(seen))
