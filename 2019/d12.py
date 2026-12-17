from aoc import *
import re
from math import lcm

pos = read(12, ['\n', re.compile(r'-?\d+'), int])
startPos = [r[:] for r in pos]
vel = [[0]*3 for _ in range(len(pos))]

def step():
    for p,v in zip(pos,vel):
        for p2 in pos:
            for i in range(3):
                if p[i] < p2[i]: v[i] += 1
                elif p[i] > p2[i]: v[i] -= 1
    for p,v in zip(pos,vel):
        for i in range(3):
            p[i] += v[i]

for _ in range(1000): step()
print('Part 1:', sum(sum(map(abs,p))*sum(map(abs,v)) for p,v in zip(pos,vel)))

dimRpt = {}
steps = 1000
while len(dimRpt) < 3:
    step()
    steps += 1
    for dim in range(3):
        if dim in dimRpt: continue
        if all(pos[cmt][dim] == startPos[cmt][dim] and vel[cmt][dim] == 0 for cmt in range(4)):
            dimRpt[dim] = steps
print('Part 2:', lcm(*dimRpt.values()))