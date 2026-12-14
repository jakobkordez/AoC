from aoc import *

data = read(5)

def collapse(data, ignore=None):
    stk = []
    for c in data:
        if c.lower() == ignore: continue
        if stk and c.lower() == stk[-1].lower() and c != stk[-1]: stk.pop()
        else: stk.append(c)
    return len(stk)

print('Part 1:', collapse(data))
print('Part 2:', min(collapse(data, c) for c in set(data.lower())))