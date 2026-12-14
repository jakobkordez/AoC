from aoc import *

data = read(3)

def solve(data):
    seen = set([(0,0)])
    y = x = 0
    for c in data:
        if c == 'v': y += 1
        elif c == '^': y -= 1
        elif c == '>': x += 1
        elif c == '<': x -= 1
        seen.add((y,x))
    return seen

print('Part 1:', len(solve(data)))
print('Part 2:', len(solve(data[::2])|solve(data[1::2])))
