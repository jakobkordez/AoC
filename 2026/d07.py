from aoc import *
import sympy as sp

data = read(7, ['\n', ' '])

symbols = dict()
def getSym(n):
    if n not in symbols:
        symbols[n] = sp.Symbol(n)
    return symbols[n]

sysx = []
sysy = []
for inst in data:
    if inst[2] == 'at':
        x,y = map(int,inst[3].split(','))
        a = getSym(inst[0])
        sysx.append(a-x)
        sysy.append(a-y)
    elif inst[2] == 'between':
        a = getSym(inst[3])
        b = getSym(inst[0])
        c = getSym(inst[5])
        sysx.append(a+c-2*b)
        sysy.append(a+c-2*b)
    else:
        x,y = map(int,inst[2].split(','))
        a = getSym(inst[0])
        b = getSym(inst[-1])
        sysx.append(b+x-a)
        sysy.append(b+y-a)

syms = [symbols['SHOVEL'], symbols['X'], *(v for k,v in symbols.items() if k not in ('SHOVEL','X'))]
(x1,x2,*_), = sp.linsolve(sysx, *syms)
(y1,y2,*_), = sp.linsolve(sysy, *syms)
print(f'Part 1: {x1},{y1}')
print(f'Part 2: {x2},{y2}')