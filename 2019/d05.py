from aoc import *
from intcode import IntcodeComputer

program = read(5, [",", int])


print("Part 1:", IntcodeComputer(program, [1]).last())
print("Part 2:", IntcodeComputer(program, [5]).last())
