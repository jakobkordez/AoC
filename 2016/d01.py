from aoc import *

data = read(1, [', '])

dy,dx = 1,0
y = x = 0
for dn in data:
    if dn[0] == 'R': dy,dx = -dx,dy
    else: dy,dx = dx,-dy
    n = int(dn[1:])
    x += n*dx
    y += n*dy
print('Part 1:', abs(y)+abs(x))

dy,dx = 1,0
y = x = 0
seen = set([(y,x)])
for dn in data:
    if dn[0] == 'R': dy,dx = -dx,dy
    else: dy,dx = dx,-dy
    for _ in range(int(dn[1:])):
        x += dx
        y += dy
        if (y,x) in seen: break
        seen.add((y,x))
    else: continue
    break
print('Part 2:', abs(y)+abs(x))