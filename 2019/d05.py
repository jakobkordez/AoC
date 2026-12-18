from aoc import *
from intcode import *

program = readProgram(5)

print("Part 1:", Computer(program, [1]).last())
print("Part 2:", Computer(program, [5]).last())
