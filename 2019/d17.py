from aoc import *
from intcode import *
from math import prod

program = readProgram(17)

c = Computer(program)

os = c.robAscii().strip().split('\n')
s = [[int(e=='#') for e in r] for r in os]
h,w = len(s), len(s[0])

crossroads = {(y,x) for y in range(1,h-1) for x in range(1,w-1) if all(s[y+dy][x+dx] for dy,dx in FOUR_NEIGHBOURS+[(0,0)])}
print('Part 1:', sum(map(prod,crossroads)))

for y,x in crossroads: s[y][x] += 1

s = [[0]*(w+2), *([0, *r , 0] for r in s), [0]*(w+2)]
h += 2
w += 2

dy,dx = -1,0
y,x = next((y+1,x+1) for y in range(h-2) for x in range(w-2) if os[y][x] == '^')
out = []
while True:
    if s[y+dx][x-dy]:
        dy,dx = dx,-dy
        out.append('R')
    elif s[y-dx][x+dy]:
        dy,dx = -dx,dy
        out.append('L')
    else: break
    c = 0
    while s[y+dy][x+dx]:
        y += dy
        x += dx
        s[y][x] -= 1
        c += 1
    out.append(str(c))


def startsWith(p, s, i):
    if i+len(s) > len(p): return False
    return all(p[i+j]==s[j] for j in range(len(s)))

def check(abc):
    mainProg = []
    i = 0
    while i < len(out):
        for j,d in enumerate(abc):
            if startsWith(out, d, i):
                i += len(d)
                mainProg.append('ABC'[j])
                break
        else: return None
    return mainProg

def solve():
    ai = 0
    for al in range(10,4,-1):
        a = out[ai:ai+al]
        if sum(map(len,a))+al-1 > 20: continue
        for bi in range(ai+al,len(out),al):
            for bl in range(10,4,-1):
                b = out[bi:bi+bl]
                if sum(map(len,b))+bl-1 > 20: continue
                for ci in range(bi+bl,len(out)):
                    for cl in range(10,4,-1):
                        c = out[ci:ci+cl]
                        if sum(map(len,c))+cl-1 > 20 or len(c) < 1: continue

                        r = check((a,b,c))
                        if r != None: return r, a, b, c


program[0] = 2
c = Computer(program)
c.feedAscii('\n'.join(map(','.join, solve())))
c.feedAscii('n') # Video mode

print('Part 2:', c.last())