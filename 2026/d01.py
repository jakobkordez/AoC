from aoc import *
from math import prod
from collections import Counter
from heapq import nlargest, nsmallest

c = Counter(read(1, ['\n', int]))

print('Part 1:', prod(nlargest(3, c, c.get)))
print('Part 2:', prod(nsmallest(3, c, c.get)))