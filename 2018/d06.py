from aoc import *
from collections import defaultdict

data = read(6, ['\n', ', ', int])
K = 10000

o = {i:tuple(p) for i,p in enumerate(data)}
q = [*o.items()]
s = [0]*len(data)
p2 = 0

seen = set()
while q:
    nq = []
    c = defaultdict(set)
    for i,p in q: c[p].add(i)
    for i,(x,y) in q:
        if s[i] >= 10000: continue
        if (x,y) in seen: continue
        seen.add((x,y))
        if sum(abs(x-pt[0])+abs(y-pt[1]) for pt in o.values()) < K: p2 += 1
        if len(c[(x,y)]) == 1:
            s[i] += 1
            for dx,dy in FOUR_NEIGHBOURS:
                nq.append((i,(x+dx,y+dy)))
    q = nq

print('Part 1:', max(e for e in s if e < 10000))
print('Part 2:', p2)