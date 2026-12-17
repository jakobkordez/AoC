from aoc import *
from intcode import IntcodeComputer

program = read(2, [",", int])

def run(noun: int, verb: int) -> int:
    c = IntcodeComputer(program, run=False)
    c.mem[1] = noun
    c.mem[2] = verb
    c.run()
    return c.mem[0]

print("Part 1:", run(12, 2))
print("Part 2:", next(noun*100+verb for noun in range(100) for verb in range(100) if run(noun, verb) == 19690720))
