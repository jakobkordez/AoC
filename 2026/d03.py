from aoc import *

data = read(3, ['\n'])

pt = [(y,x) for y,r in enumerate(data) for x,e in enumerate(r) if e == '#']
pts = set(pt)

p1 = p2 = 0
for ia,(ay,ax) in enumerate(pt):
    for by,bx in pt[ia+1:]:
        dy = by-ay
        dx = bx-ax
        c = ay+dx, ax-dy
        d = by+dx, bx-dy
        if c in pts and d in pts:
            if dy == 0: p1 += 1
            elif dx >= 0: p2 += 1
print('Part 1:', p1)
print('Part 2:', p2)