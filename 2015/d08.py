from aoc import *

data = read(8, ['\n'])

print('Part 1:', sum(len(r)-len(eval(r)) for r in data))
print('Part 2:', sum(r.count('\\')+r.count('"')+2 for r in data))
