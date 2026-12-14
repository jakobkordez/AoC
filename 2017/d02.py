from aoc import *

data = read(2, ['\n', '\t', int])

print('Part 1:', sum(max(r)-min(r) for r in data))
print('Part 2:', sum(next(a//b for a in r for b in r if a%b==0 and a!=b) for r in data))
