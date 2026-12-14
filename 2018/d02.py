from aoc import *
from collections import Counter

data = read(2, ['\n'])

p1 = list(map(Counter,data))
def solveP1(n): return sum(1 for r in p1 if any(v==n for v in r.values()))
print('Part 1:', solveP1(2) * solveP1(3))

data.sort()
print('Part 2:', ''.join(next(w for a,b in zip(data,data[1:]) if len(w:=[c for c,d in zip(a,b) if c==d]) == len(a)-1)))