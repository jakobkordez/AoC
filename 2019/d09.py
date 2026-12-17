from aoc import *
from intcode import IntcodeComputer

program = read(9, [",", int])

c = IntcodeComputer(program)
print("Part 1:", c.feedAndSteal(1))
c = IntcodeComputer(program)
print("Part 2:", c.feedAndSteal(2))
