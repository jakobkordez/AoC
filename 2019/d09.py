from aoc import *
from intcode import *

program = readProgram(9)

c = Computer(program)
print("Part 1:", c.feedAndSteal(1))
c = Computer(program)
print("Part 2:", c.feedAndSteal(2))
