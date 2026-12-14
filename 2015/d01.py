from aoc import *

data = read(1, [list, lambda e: 1 if e=='(' else -1])

print('Part 1:', sum(data))
print('Part 2:', rollSum(data).index(-1)+1)
