from aoc import *
from itertools import permutations

data = read(9, ['\n', ' '])
s = set()
d = {}
for a,_,b,_,c in data:
    c = int(c)
    s.add(a)
    s.add(b)
    d[(a,b)] = d[(b,a)] = c

paths = [sum(map(d.get,zip(perm,perm[1:]))) for perm in permutations(s,len(s))]
print('Part 1:', min(paths))
print('Part 2:', max(paths))