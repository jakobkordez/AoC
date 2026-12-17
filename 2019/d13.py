from aoc import *
from intcode import IntcodeComputer

program = read(13, [',', int])
program[0] = 2
c = IntcodeComputer(program)

px = 18
p1 = 0
while not c.isDone():
    x = c.steal()
    y = c.steal()
    t = c.steal()
    if x == -1 and y == 0: score = t
    elif t == 4: c.feed(clamp(-1,x-px,1))
    elif t == 3: px = x
    elif t == 2: p1 += 1
print('Part 1:', p1)
print('Part 2:', score)