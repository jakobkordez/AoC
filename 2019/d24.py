from aoc import *
from collections import Counter

data = read(24, ['\n', list, lambda x: x=='#'])
N=5

pts = set((y-2,x-2) for y in range(N) for x in range(N) if data[y][x])

def neighboursOf(y,x):
    return [(y+dy,x+dx) for dy,dx in FOUR_NEIGHBOURS if -2<=y+dy<=2 and -2<=x+dx<=2]

def minute(p):
    check = Counter(nbr for pos in p for nbr in neighboursOf(*pos)+[pos])
    return set(pos for pos,n in check.items() if (pos in p and n==2) or (pos not in p and 1<=n<=2))

seen = set()
while True:
    r = sum(2**((y+2)*N+(x+2)) for y,x in pts)
    if r in seen: break
    seen.add(r)
    pts = minute(pts)
print('Part 1:', r)

pts = set((0,y-2,x-2) for y in range(N) for x in range(N) if data[y][x])

def neighboursOf(dep,y,x):
    ret = []
    # Above
    if y == -2: ret.append((dep-1,-1,0))
    elif y == 1 and x == 0: ret.extend((dep+1,2,xx) for xx in range(-2,3))
    else: ret.append((dep,y-1,x))
    # Below
    if y == 2: ret.append((dep-1,1,0))
    elif y == -1 and x == 0: ret.extend((dep+1,-2,xx) for xx in range(-2,3))
    else: ret.append((dep,y+1,x))
    # Left
    if x == -2: ret.append((dep-1,0,-1))
    elif x == 1 and y == 0: ret.extend((dep+1,yy,2) for yy in range(-2,3))
    else: ret.append((dep,y,x-1))
    # Right
    if x == 2: ret.append((dep-1,0,1))
    elif x == -1 and y == 0: ret.extend((dep+1,yy,-2) for yy in range(-2,3))
    else: ret.append((dep,y,x+1))
    return ret

for _ in range(200): pts = minute(pts)
print('Part 2:', len(pts))
