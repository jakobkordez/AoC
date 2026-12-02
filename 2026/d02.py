from aoc import *
from collections import Counter

data = read(2, [list, '_oygbvr'.index])

p1 = 0
pos = 6
for e in data:
    d = (e-pos)%6
    if d == 0: d = 6
    p1 += d
    pos = e
print('Part 1:', p1)

p2 = 0
pos = 6
for e,n in sorted(Counter(data).items(), reverse=True):
    p2 += n*6 + e-pos
    pos = e
print('Part 2:', p2)