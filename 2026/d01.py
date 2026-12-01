from aoc import *
from math import prod
from collections import Counter
from heapq import nlargest, nsmallest

data = read(1, ['\n', int])

c = Counter(data)
print('Part 1:', prod(nlargest(3, c, lambda x: c[x])))
print('Part 2:', prod(nsmallest(3, c, lambda x: c[x])))