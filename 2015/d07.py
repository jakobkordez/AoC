from aoc import *
from functools import cache

data = read(7, ['\n', ' '])

comp = (1<<16)-1

circ = dict()
for *inst,_,target in data:
    circ[target] = inst

@cache
def calc(wire):
    if wire not in circ: return int(wire)
    inst = circ[wire]
    if len(inst) == 1: return calc(inst[0])
    if inst[0] == 'NOT': return comp ^ calc(inst[1])
    if inst[1] == 'AND': return calc(inst[0]) & calc(inst[2])
    if inst[1] == 'OR': return calc(inst[0]) | calc(inst[2])
    if inst[1] == 'LSHIFT': return (calc(inst[0]) << int(inst[2])) & comp
    if inst[1] == 'RSHIFT': return (calc(inst[0]) >> int(inst[2])) & comp

circ['b'] = [p1:=calc('a')]
calc.cache_clear()
print('Part 1:', p1)
print('Part 2:', calc('a'))