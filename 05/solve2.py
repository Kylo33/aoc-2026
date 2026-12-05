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
seen = set()

st = [0]
while st:
    x = st.pop()
    if x > 9999:
        continue
    if x in seen:
        continue
    seen.add(x)

    for instruction in instructions:
        st.append(act(x, instruction))

print(sum(seen))
