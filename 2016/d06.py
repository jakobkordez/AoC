from aoc import *
from collections import Counter

data = read(6, ['\n', list])

counters = list(map(Counter,zip(*data)))
print('Part 1:', ''.join(max(c, key=c.get) for c in counters))
print('Part 2:', ''.join(min(c, key=c.get) for c in counters))