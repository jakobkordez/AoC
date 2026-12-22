from aoc import *
from collections import deque, defaultdict

data = read(20, ['\n', list], rstrip='\n')
h,w = len(data),len(data[0])

pts = []

for y in range(h-1):
    for x in range(w-1):
        if not data[y][x].isalpha(): continue
        if y > 0 and data[y-1][x].isalpha(): continue
        if x > 0 and data[y][x-1].isalpha(): continue
        tag = data[y][x]
        if data[y+1][x].isalpha():
            tag += data[y+1][x]
            if y+2 < h and data[y+2][x] == '.':
                target = (y+2,x)
            elif y > 0 and data[y-1][x] == '.':
                target = (y-1,x)
            else:
                assert(False)
        elif data[y][x+1].isalpha():
            tag += data[y][x+1]
            if x+2 < w and data[y][x+2] == '.':
                target = (y,x+2)
            elif x > 0 and data[y][x-1] == '.':
                target = (y,x-1)
            else:
                assert(False)
        else:
            assert(False)
        pts.append((tag, int(x==0 or x==w-2 or y==0 or y==h-2), *target))


ptMap = {(y,x):(a,b) for a,b,y,x in pts}
rvMap = {(a,b):(y,x) for a,b,y,x in pts}
edges = defaultdict(list)
for a,b,sy,sx in pts:
    seen = set()
    q = deque([(sy,sx,0)])
    while q:
        y,x,d = q.popleft()
        if (y,x) in seen: continue
        seen.add((y,x))
        if d != 0 and (y,x) in ptMap: edges[(sy,sx)].append((y,x,d))
        for ny,nx in fourNeighbours(y,x):
            if data[ny][nx] == '.' and (ny,nx) not in seen:
                q.append((ny,nx,d+1))

from heapq import heappop, heappush

def solve():
    q = [(0,*rvMap[('AA',1)])]
    seen = set()
    while q:
        d,y,x = heappop(q)
        if (y,x) in seen: continue
        seen.add((y,x))
        for ny,nx,dd in edges[(y,x)]:
            a,b = ptMap[(ny,nx)]
            if a == 'ZZ': return d+dd
            if a == 'AA': continue
            ny,nx = rvMap[(a,1-b)]
            heappush(q, (d+dd+1,ny,nx))

print('Part 1:', solve())


def solve():
    q = [(0,0,*rvMap[('AA',1)])]
    seen = set()
    while q:
        d,lvl,y,x = heappop(q)
        if (lvl,y,x) in seen: continue
        seen.add((lvl,y,x))
        for ny,nx,dd in edges[(y,x)]:
            a,b = ptMap[(ny,nx)]
            if a == 'ZZ' and lvl == 0: return d+dd
            if a == 'AA' or a == 'ZZ': continue
            if lvl == 0 and b==1: continue
            ny,nx = rvMap[(a,1-b)]
            heappush(q, (d+dd+1,lvl+(1 if b==0 else -1),ny,nx))

print('Part 2:', solve())
