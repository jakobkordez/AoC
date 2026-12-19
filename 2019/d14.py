from aoc import *
import re
from math import ceil
from collections import defaultdict

data = read(14, ['\n', re.compile(r'\d+ \w+'), ' '])

m = {}
for *s, (tc, t) in data:
    assert(t not in m)
    m[t] = int(tc), [(int(a),b) for a,b in s]

def solve(fuel):
    ore = 0
    leftover = defaultdict(int)
    def get(target, count):
        if target == 'ORE':
            nonlocal ore
            ore += count
            return
        spare = min(count,leftover[target])
        if spare:
            count -= spare
            leftover[target] -= spare
        tc, req = m[target]
        mult = ceil(count/tc)
        leftover[target] += (mult * tc)-count
        for a,b in req: get(b, a*mult)
    get('FUEL', fuel)
    return ore

print('Part 1:', solve(1))

TRILL = 1000000000000
b = 10
while solve(b) < TRILL:
    b *= 10
a = b//10

while a+1 < b:
    c = (a+b)//2
    if solve(c) <= TRILL: a = c
    else: b = c

print('Part 2:', a)
