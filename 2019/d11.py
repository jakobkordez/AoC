from aoc import *
from collections import defaultdict
from intcode import IntcodeComputer

program = read(11, [',', int])

def solve(startColor):
    mp = defaultdict(int)
    y = x = 0
    dy,dx = -1,0
    robot = IntcodeComputer(program, [startColor])
    while not robot.isDone():
        mp[(y,x)] = robot.steal()
        if robot.steal() == 0: dy,dx = -dx,dy
        else: dy,dx = dx,-dy
        x += dx
        y += dy
        robot.feed(mp[(y,x)])
    return mp

print('Part 1:', len(solve(0)))

print('Part 2:')
p2 = solve(1)
miny,minx = map(min,zip(*p2))
maxy,maxx = map(max,zip(*p2))
for y in range(miny,maxy+1):
    print(' '.join(' #'[p2[(y,x)]] for x in range(minx,maxx+1)))
