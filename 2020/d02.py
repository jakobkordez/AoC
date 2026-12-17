from aoc import *
import re

data = read(2, ['\n', re.compile(r'\w+')])

print('Part 1:', sum(int(a) <= p.count(c) <= int(b) for a,b,c,p in data))
print('Part 2:', sum((p[int(a)-1]==c) ^ (p[int(b)-1]==c) for a,b,c,p in data))
