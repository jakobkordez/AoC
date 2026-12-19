from aoc import *
from intcode import *

program = readProgram(15)

c = Computer(program)

y = x = 0
mp = {(y,x): 1}

def draw():
    miny,minx = map(min,zip(*mp))
    maxy,maxx = map(max,zip(*mp))
    for py in range(miny,maxy+1):
        print(''.join('D' if y==py and x==px else '# O?'[mp.get((py,px),3)] for px in range(minx,maxx+1)))


def dfs(dep=1):
    global x,y,ox,oy
    for d,dy,dx in [(1,-1,0), (2,1,0), (3,0,-1), (4,0,1)]:
        if (y+dy,x+dx) in mp: continue
        mp[(y+dy,x+dx)] = res = c.feedAndSteal(d)
        if res == 0: continue # Wall
        if res == 2: print('Part 1:', dep); oy,ox=y+dy,x+dx
        y += dy
        x += dx
        dfs(dep+1)
        y -= dy
        x -= dx
        c.feedAndSteal([0,2,1,4,3].index(d))

dfs()

q = [(oy,ox)]
p2 = -1
while q:
    p2 += 1
    nq = set()
    for y,x in q:
        mp[(y,x)] = 2
        for dy,dx in FOUR_NEIGHBOURS:
            if mp[(y+dy,x+dx)] == 1:
                nq.add((y+dy,x+dx))
    q = nq

print('Part 2:', p2)

