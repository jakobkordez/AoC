from aoc import *
from intcode import *

program = readProgram(23)

def solve(part):
    net = [Computer(program, [addr]) for addr in range(50)]
    nat = None
    natSent = set()

    while True:
        isIdle = True
        for c in net:
            c.feed(-1)
            if not c.hasOutput(): continue
            isIdle = False
            addr, x, y = c.rob(3)
            if addr == 255:
                if part == 1: return y
                nat = x,y
            else: net[addr].feed(x,y)
        if isIdle:
            if nat[1] in natSent: return nat[1]
            natSent.add(nat[1])
            net[0].feed(*nat)

print('Part 1:', solve(1))
print('Part 2:', solve(2))