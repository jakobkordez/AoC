from aoc import *
import re

data = read(3, ['\n', re.compile(r'\d+'), int])

def solve(data): return sum(a[0]+a[1] > a[2] for a in map(sorted,data))

print('Part 1:', solve(data))
print('Part 2:', solve(splitByCount([e for r in zip(*data) for e in r], 3)))
