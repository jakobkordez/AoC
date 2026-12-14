from aoc import *
from collections import Counter

data = read(4, ['\n', ' '])

print('Part 1:', sum(len(p) == len(set(p)) for p in data))
print('Part 2:', sum(all(Counter(a)!=Counter(b) for i,a in enumerate(p) for b in p[i+1:]) for p in data))