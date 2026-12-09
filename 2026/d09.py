from aoc import *
from collections import deque
import numpy as np

def dim(grid):
    dims = []
    while type(grid) is list:
        dims.append(len(grid))
        grid = grid[0]
    return tuple(dims)

data = read(9, ['\n', list])
h,w = dim(data)

def flatten(grid): return (e for row in grid for e in row)
def enumerate2d(grid): return (((y,x),e) for y,row in enumerate(grid) for x,e in enumerate(row))

def isIn(y,x): return 0 <= y < h and 0 <= x < w
def get(data, y, x): return data[y][x] if isIn(y,x) else '#'

def checkNeighbours(data, y, x):
    top = get(data,y-1,x)
    topB = top in '#-LJ'
    topR = top in '|7F'
    right = get(data,y,x+1)
    rightB = right in '#|FL'
    rightR = right in '-7J'
    bot = get(data,y+1,x)
    botB = bot in '#-F7'
    botR = bot in '|JL'
    left = get(data,y,x-1)
    leftB = left in '#|7J'
    leftR = left in '-FL'
    return (topB,topR),(rightB,rightR),(botB,botR),(leftB,leftR)

def validOn(data, y, x):
    (topB,topR),(rightB,rightR),(botB,botR),(leftB,leftR) = checkNeighbours(data,y,x)
    opts = set('|-F7LJ')
    if topR: opts &= set('|LJ')
    if topB: opts -= set('|LJ')
    if rightR: opts &= set('-FL')
    if rightB: opts -= set('-FL')
    if botR: opts &= set('|7F')
    if botB: opts -= set('|7F')
    if leftR: opts &= set('-7J')
    if leftB: opts -= set('-7J')
    return opts

def deterministicFill(data):
    q = deque(p for p,e in enumerate2d(data) if e == '.')
    while q:
        y,x = q.popleft()
        if data[y][x] != '.': continue
        (topB,topR),(rightB,rightR),(botB,botR),(leftB,leftR) = checkNeighbours(data,y,x)
        if sum((topB, rightB, botB, leftB)) > 2: return False
        if sum((topR, rightR, botR, leftR)) > 2: return False
        if (topR and botR) or (leftB and rightB): data[y][x] = '|'
        elif (topR and rightR) or (leftB and botB): data[y][x] = 'L'
        elif (topR and leftR) or (rightB and botB): data[y][x] = 'J'
        elif (leftR and rightR) or (topB and botB): data[y][x] = '-'
        elif (botR and leftR) or (topB and rightB): data[y][x] = '7'
        elif (botR and rightR) or (topB and leftB): data[y][x] = 'F'
        else: continue
        q.extend((y+dy,x+dx) for dy,dx in FOUR_NEIGHBOURS if isIn(y+dy,x+dx))
    return True


def calcTime(data):
    d = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    return sum(d[e]*(1+y+1000*x) for (y,x),e in enumerate2d(data) if e in d)

deterministicFill(data)
print('Part 1:', calcTime(data))

def validateSingle(data, y, x):
    return data[y][x] in validOn(data, y, x)

def neighbours(e,y,x):
    if e == '|': return (y-1,x),(y+1,x)
    elif e == '-': return (y,x-1),(y,x+1)
    elif e == '7': return (y+1,x),(y,x-1)
    elif e == 'F': return (y+1,x),(y,x+1)
    elif e == 'L': return (y-1,x),(y,x+1)
    elif e == 'J': return (y-1,x),(y,x-1)

def validate(data):
    for (y,x),e in enumerate2d(data):
        if e == '.' or e == '#': continue
        if not validateSingle(data, y, x): return -1
    q = deque([next((y,x) for (y,x),e in enumerate2d(data) if e != '#')])
    seen = set()
    loop = True
    while q:
        y,x = q.popleft()
        if (y,x) in seen: continue
        seen.add((y,x))
        e = get(data,y,x)
        if e == '#': return -1
        elif e == '.': loop = False
        else: q.extend(neighbours(e,y,x))
    return len(seen) if loop else 0

pathLen = sum(1 for e in flatten(data) if e != '#')



def btEst(data):
    yx = next(((y,x) for (y,x),e in enumerate2d(data) if e == '.'), None)
    y,x = yx
    for c in validOn(data,y,x):
        dataCopy = [r[:] for r in data]
        dataCopy[y][x] = c
        if not validateSingle(dataCopy, y, x): continue
        if not deterministicFill(dataCopy): continue
        val = validate(dataCopy)
        if val > 0: return val
        if val != 0: continue
        sol = btEst(dataCopy)
        if sol: return sol
    return 0

def backtracking(data, dep=0):
    yx = next(((y,x) for (y,x),e in enumerate2d(data) if e == '.'), None)
    # yx = min(((y,x) for (y,x),e in enumerate2d(data) if e == '.'), default=None, key=lambda e: sum(e))
    # yx = max(((y,x) for (y,x),e in enumerate2d(data) if e == '.'), default=None, key=lambda e: sum(get(data,e[0]+dy,e[1]+dx) != '.' for dy,dx in FOUR_NEIGHBOURS))
    # if not yx:
    #     print('at the end')
    #     return None
    y,x = yx
    print(dep, validOn(data,y,x))
    pq = []
    for c in validOn(data,y,x):
        dataCopy = [r[:] for r in data]
        dataCopy[y][x] = c
        if not validateSingle(dataCopy, y, x): continue
        val = deterministicFill(dataCopy)
        if not val: continue
        score = btEst(dataCopy)
        pq.append((score, dataCopy))
    pq.sort(reverse=True)
    print([score for score,_ in pq])
    for _,dataCopy in pq:
        val = validate(dataCopy)
        if val == pathLen: return dataCopy
        if val > 0: print(pathLen, val)
        if val != 0: continue
        sol = backtracking(dataCopy, dep+1)
        if sol: return sol
    return None

def backtracking2(data):
    last = 0,0


# for r in data: print(''.join(r))
bt = backtracking(data)
# bt = backtracking2(data)
assert(bt and 'Must find solution')
# for r in bt: print(''.join(r))
print('Part 2:', calcTime(bt))
