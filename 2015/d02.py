from aoc import *

data = list(map(sorted,read(2, ['\n', 'x', int])))

print('Part 1:', sum(3*a*b + 2*a*c + 2*b*c for a,b,c in data))
print('Part 2:', sum(2*a+2*b+a*b*c for a,b,c in data))
