from aoc import *
import re
from collections import defaultdict, deque
from functools import cache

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

@cache
def dist(a,b):
    seen = set([a])
    q = deque([(a,0)])
    while q:
        cur,dis = q.popleft()
        for dd in d[cur]:
            if dd in seen: continue
            seen.add(dd)
            if dd == b: return dis+1
            q.append((dd,dis+1))


def find(n, cond=[]):
    cond.extend([(1,47,30), (2,29,59), (3,56,35)])
    t = dist(cond[0][0],n)
    return next((x,y) for x in range(cond[0][1]-t, cond[0][1]+t+1) for y in range(cond[0][2]-t, cond[0][2]+t+1) if all(abs(x-px)+abs(y-py) == dist(id,n) for id,px,py in cond))


p2x,p2y = find(2026,[(e,*find(e)) for e in d if len(d[e])==2])
print(f'Part 2: {p2x},{p2y}')