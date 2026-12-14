from aoc import *
from itertools import count
from collections import defaultdict

data = int(read(3))

def solve(data):
    n = 1
    y,x = 0,0
    for i in count(1):
        x += 1
        y += 1
        for dy,dx in [(-1,0),(0,-1),(1,0),(0,1)]:
            for _ in range(2*i):
                n += 1
                y += dy
                x += dx
                if n == data: return abs(y)+abs(x)
print('Part 1:', solve(data))


def solve(data):
    y,x = 0,0
    d = defaultdict(int)
    d[(0,0)] = 1
    for i in count(1):
        x += 1
        y += 1
        for dy,dx in [(-1,0),(0,-1),(1,0),(0,1)]:
            for _ in range(2*i):
                y += dy
                x += dx
                n = d[(y,x)] = sum(d[(y+yy,x+xx)] for yy,xx in EIGHT_NEIGHBOURS)
                if n > data: return n
print('Part 2:', solve(data))
