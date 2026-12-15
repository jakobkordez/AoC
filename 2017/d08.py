from aoc import *
from collections import defaultdict

data = read(8, ['\n', ' '])

reg = defaultdict(int)
p2 = 0
for r,op,opn,_,pcReg,cmp,cmpVal in data:
    cmpVal = int(cmpVal)
    precon = False
    if cmp == '<': precon = reg[pcReg] < cmpVal
    elif cmp == '<=': precon = reg[pcReg] <= cmpVal
    elif cmp == '>': precon = reg[pcReg] > cmpVal
    elif cmp == '>=': precon = reg[pcReg] >= cmpVal
    elif cmp == '==': precon = reg[pcReg] == cmpVal
    elif cmp == '!=': precon = reg[pcReg] != cmpVal
    if not precon: continue
    if op == 'inc': reg[r] += int(opn)
    if op == 'dec': reg[r] -= int(opn)
    p2 = max(p2, reg[r])

print('Part 1:', max(reg.values()))
print('Part 2:', p2)