from aoc import *
from collections import deque
from functools import cache

data = read(12, ['\n'*3, '\n'*2])
N = len(data[0][1].split())
HN = N//2

exp = {}
mnd = {}
for r, e, m in data:
    r = r[6]
    e = split(e, ['\n', list])
    m = split(m, ['\n', list])
    exp[r] = e
    mnd[r] = m


def solveMundane(room, sy, sx):
    m = mnd[room]
    seen = set()
    q = [(sy,sx,1)]
    r = []
    while q:
        y,x,d = q.pop()
        if (y,x) in seen: continue
        seen.add((y,x))
        for dy,dx in FOUR_NEIGHBOURS:
            ny,nx = y+dy,x+dx
            if 0 <= ny < N and 0 <= nx < N and m[ny][nx] == '.' and (ny,nx) not in seen:
                if ny <= 0 or ny >= N-1 or nx <= 0 or nx >= N-1:
                    r.append((ny, nx, d+1))
                else:
                    q.append((ny, nx, d+1))
    return r

@cache
def solve(room, dep, sy, sx):
    if dep < 0: return solveMundane(room, sy, sx)
    
    r = []
    q = deque([(sy,sx,sy,sx,0)])
    while q:
        sy,sx,oy,ox,sd = q.pop()
        for y,x,d in solve(exp[room][sy][sx], dep-1, oy, ox):
            ny = sy+y//HN-1
            nx = sx+x//HN-1
            if ny < 0 or nx < 0 or ny >= N or nx >= N:
                r.append((clamp(0,ny,N-1), clamp(0,nx,N-1), sd+d))
            else:
                q.append((ny, nx, N-y-1, N-x-1, sd+d))
    return r


print('Part 1:', solve('T', 8, HN, 0)[0][2]-1)
