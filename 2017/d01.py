from aoc import *

data = read(1, [list, int])

def solve(n): return sum(a for a,b in zip(data,roll(data,n)) if a==b)

print('Part 1:', solve(1))
print('Part 2:', solve(len(data)//2))
