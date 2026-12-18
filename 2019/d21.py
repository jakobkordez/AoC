from aoc import *
from intcode import *

program = readProgram(21)

def solve(part=1):
    c = Computer(program)

    c.feedAscii('OR A T')
    c.feedAscii('AND B T')
    c.feedAscii('AND C T')
    c.feedAscii('NOT T J')
    c.feedAscii('AND D J')

    if part == 1:
        c.feedAscii('WALK')
    else:
        c.feedAscii('NOT E T')
        c.feedAscii('AND E T')
        c.feedAscii('OR E T')
        c.feedAscii('OR H T')
        c.feedAscii('AND T J')
        c.feedAscii('RUN')

    return c.last()

print('Part 1:', solve(1))
print('Part 2:', solve(2))
