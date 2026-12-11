from aoc import *
from collections import deque
from itertools import chain

data = read(9, ['\n', list])
h,w = len(data),len(data[0])

def flatten(grid): return (e for row in grid for e in row)
def enumerate2d(grid): return (((y,x),e) for y,row in enumerate(grid) for x,e in enumerate(row))

def isIn(y,x): return 0 <= y < h and 0 <= x < w
def get(data, y, x): return data[y][x] if isIn(y,x) else '#'
def fourNeighbours(y,x): return ((y+dy,x+dx) for dy,dx in FOUR_NEIGHBOURS)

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
    if sum((topB, rightB, botB, leftB)) > 2 or sum((topR, rightR, botR, leftR)) > 2: return ''
    if (topR and botR) or (leftB and rightB): return '|'
    elif (topR and rightR) or (leftB and botB): return 'L'
    elif (topR and leftR) or (rightB and botB): return 'J'
    elif (leftR and rightR) or (topB and botB): return '-'
    elif (botR and leftR) or (topB and rightB): return '7'
    elif (botR and rightR) or (topB and leftB): return 'F'
    f = ''
    if not(topB or botB or leftR or rightR): f += '|'
    if not(leftB or rightB or topR or botR): f += '-'
    if not(topB or rightB or leftR or botR): f += 'L'
    if not(topB or leftB or rightR or botR): f += 'J'
    if not(botB or leftB or rightR or topR): f += '7'
    if not(botB or rightB or topR or leftR): f += 'F'
    return f

def deterministicFill(data, init):
    q = deque(init)
    filled = []
    while q:
        y,x = q.popleft()
        if data[y][x] != '.': continue
        valid = validOn(data,y,x)
        if valid == '': return None
        if len(valid) == 1:
            filled.append((y,x))
            data[y][x] = valid
            q.extend(e for e in fourNeighbours(y,x) if isIn(*e))
    return filled


def calcTime(data):
    d = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    return sum(d[e]*(1+y+1000*x) for (y,x),e in enumerate2d(data) if e in d)

deterministicFill(data, (p for p,e in enumerate2d(data) if e == '.'))
print('Part 1:', calcTime(data))


def neighbours(e,y,x):
    if e == '|': return (y-1,x),(y+1,x)
    elif e == '-': return (y,x-1),(y,x+1)
    elif e == '7': return (y+1,x),(y,x-1)
    elif e == 'F': return (y+1,x),(y,x+1)
    elif e == 'L': return (y-1,x),(y,x+1)
    elif e == 'J': return (y-1,x),(y,x-1)

def validate(data, y,x, seen):
    q = deque([(y,x)])
    count = 0
    loop = True
    while q:
        y,x = q.popleft()
        if (y,x) in seen: continue
        seen.add((y,x))
        count += 1
        e = get(data,y,x)
        if e == '#': return -1
        elif e == '.': loop = False
        else: q.extend(neighbours(e,y,x))
    return count if loop else 0

expectedLoop = sum(1 for e in flatten(data) if e != '#')
def tryChar(data, y, x, c):
    data = [r[:] for r in data]
    data[y][x] = c

    fill = deterministicFill(data, ((y2,x2) for y2,x2 in fourNeighbours(y,x) if isIn(y2,x2)))
    if fill is None: return False

    seen = set()
    for y,x in chain([(y,x)], fill):
        if (y,x) in seen: continue
        val = validate(data, y, x, seen)
        if val == expectedLoop: return True
        if val != 0: return False
    return True


q = deque(p for p,e in enumerate2d(data) if e == '.')
while q:
    y,x = q.popleft()
    if data[y][x] != '.': continue

    c = [c for c in validOn(data, y,x) if tryChar(data,y,x,c)]
    if len(c) == 0: raise 'YIKES'
    if len(c) == 1: data[y][x] = c[0]
    else: q.append((y,x))


print('Part 2:', calcTime(data))
