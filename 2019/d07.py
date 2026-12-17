from aoc import *
from itertools import permutations
from intcode import IntcodeComputer

program = read(7, [",", int])

def solve(phases):
    amps = [IntcodeComputer(program, [phase]) for phase in phases]
    val = 0
    while not amps[-1].isDone():
        for amp in amps:
            val = amp.feedAndSteal(val)
    return val

print("Part 1:", max(map(solve, permutations(range(5)))))
print("Part 2:", max(map(solve, permutations(range(5,10)))))
