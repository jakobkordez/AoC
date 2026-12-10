from aoc import *
from collections import deque
from math import prod
from heapq import nsmallest
from itertools import count

shelters = read(10, ['\n\n', '\n', list])

def enumerate2d(grid): return (((y,x),e) for y,row in enumerate(grid) for x,e in enumerate(row))

def solveRobot(shelter, y, x):
    q = deque([(y,x,0)])
    seen = set()
    while q:
        y,x,d = q.popleft()
        if shelter[y][x] == 'S': return d
        if shelter[y][x] == '#': continue
        if (y,x) in seen: continue
        seen.add((y,x))
        for dy,dx in FOUR_NEIGHBOURS: q.append((y+dy,x+dx,d+1))

def solveShelter(shelter):
    return sum(solveRobot(shelter, y, x) for (y,x),e in enumerate2d(shelter) if e == '@')

print('Part 1:', prod(map(solveShelter,shelters)))

def prepareDistanceMap(shelter):
    w = len(shelter[0])
    dmp = [[-1]*w for _ in range(len(shelter))]
    q = deque((y,x,0) for (y,x),e in enumerate2d(shelter) if e == 'S')
    while q:
        y,x,d = q.popleft()
        if dmp[y][x] != -1 or shelter[y][x] == '#': continue
        dmp[y][x] = d
        for dy,dx in FOUR_NEIGHBOURS: q.append((y+dy,x+dx,d+1))
    return dmp


K = 10000
def solveShelter(shelter):
    dmp = prepareDistanceMap(shelter)
    init = tuple((y,x) for (y,x),e in enumerate2d(shelter) if e == '@')
    def calc(pos): return sum(dmp[y][x] for y,x in pos)
    seen = set()
    
    q = [init]
    for d in count():
        nq = []
        for pos in q:
            if pos in seen: continue
            seen.add(pos)
            if all(shelter[y][x]=='S' for y,x in pos): return d
            for dy,dx in FOUR_NEIGHBOURS:
                npos = tuple(((y+dy,x+dx) if shelter[y+dy][x+dx] != '#' else (y,x)) for y,x in pos)
                if npos in seen: continue
                if not any(dmp[ny][nx] < dmp[y][x] for (y,x),(ny,nx) in zip(pos,npos)): continue
                nq.append(npos)
        q = nsmallest(K, nq, key=calc) if len(nq) > K else nq

print('Part 2:', prod(map(solveShelter,shelters)))
