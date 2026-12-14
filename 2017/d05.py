from aoc import *

data = read(5, ['\n', int])

def solve(data, part2):
    data = list(data)
    i = 0
    sol = 0
    while 0 <= i < len(data):
        sol += 1
        tmp = i + data[i]
        data[i] += -1 if data[i] >= 3 and part2 else 1
        i = tmp
    return sol
print('Part 1:', solve(data, False))
print('Part 2:', solve(data, True))
