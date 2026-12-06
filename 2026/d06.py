from aoc import *
import re
from collections import defaultdict, deque

data = read(6, ["\n", re.compile(r"\d+"), int])

d = defaultdict(list)

for start, *othr in data:
    for o in othr:
        d[start].append(o)
        d[o].append(start)

s = {*d}
dd = dict(d)
while len(s) > 1:
    ns = set()
    for ss in s:
        if len(dd[ss]) == 4:
            ns.add(ss)
    s = ns
    dd = {a: [e for e in b if e in s] for a, b in dd.items() if a in s}
print("Part 1:", s.pop())
