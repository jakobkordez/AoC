from aoc import *

data = read(1, ['\n', int])

s = set(data)
print('Part 1:', next(a*(2020-a) for a in data if 2020-a in s))
print('Part 2:', next(a*b*(2020-a-b) for a in data for b in data if 2020-a-b in s))
