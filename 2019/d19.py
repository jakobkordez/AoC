from aoc import *
from intcode import *

program = read(19, [',', int])

def getAt(y,x): return IntcodeComputer(program, [x,y]).steal()

N = 50
print('Part 1:', sum(getAt(y,x) for x in range(N) for y in range(N)))

B = 100
a = 0
b = 10000
while a+1 < b:
    y = (a+b)//2
    for x in range(y,0,-1):
        if getAt(y,x): break
    if getAt(y+B-1,x-B+1): b = y
    else: a = y

y = b
for x in range(y,0,-1):
    if getAt(y,x): break
assert(getAt(y+B-1,x-B+1))
print('Part 2:', (x-B+1)*10000+y)