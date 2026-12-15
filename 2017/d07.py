from aoc import *
import re

data = read(7, ['\n', re.compile(r'\w+')])

subs = set()
d = {}
for p,w,*sub in data:
    subs.update(sub)
    d[p] = int(w),sub

root = (set(d)-subs).pop()
print('Part 1:', root)

def solve(node):
    w,subs = d[node]
    if not subs: return w,None
    subv = list(map(solve,subs))
    for e in subv:
        if e[1]: return e
    v = sorted(subv)[len(subv)//2][0]
    for k,(s,_) in zip(subs,subv):
        if v != s: return _,d[k][0]+v-s
    return v*len(subs)+w,None

print('Part 2:', solve(root)[1])
