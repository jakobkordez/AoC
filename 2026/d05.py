from aoc import *
from collections import deque

data = read(5, [" "])


def op(e, c):
    if c == "[oct]":
        return int(oct(e)[2:])
    elif c == "[bksp]":
        return e // 10
    elif c[1] == "*":
        return e * int(c[2:-1])
    elif c[1] == "/":
        return e // int(c[2:-1])
    elif c[2] == "-":
        return int(str(e).replace(c[1], c[4]))
    else:
        return 10 * e + int(c[1:-1])


def solve(e, d=3):
    ee = set([e])
    if d == 0:
        return ee
    for c in data:
        ee |= solve(op(e, c), d - 1)
    return ee


print("Part 1:", sum(solve(0)))

ee = set([0])
q = deque([0])
while q:
    e = q.popleft()
    for c in data:
        ne = op(e, c)
        if ne < 10000 and ne not in ee:
            ee.add(ne)
            q.append(ne)
print("Part 2:", sum(ee))
