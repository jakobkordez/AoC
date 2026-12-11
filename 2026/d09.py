from aoc import *
from collections import deque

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

# def draw(data):
#     rp = {'-':'─', '|':'│', 'F':'╭', '7':'╮', 'J':'╯', 'L':'╰', '.':'·', '#':'█'}
#     print(*(''.join(rp.get(c,c) for c in r) for r in data), sep='\n')
# draw(data)

def validateSingle(data, y, x):
    return data[y][x] in validOn(data, y, x)

def neighbours(e,y,x):
    if e == '|': return (y-1,x),(y+1,x)
    elif e == '-': return (y,x-1),(y,x+1)
    elif e == '7': return (y+1,x),(y,x-1)
    elif e == 'F': return (y+1,x),(y,x+1)
    elif e == 'L': return (y-1,x),(y,x+1)
    elif e == 'J': return (y-1,x),(y,x-1)

def validate(data, y,x, seen):
    # for (y,x),e in enumerate2d(data):
    #     if e == '.' or e == '#': continue
    #     if not validateSingle(data, y, x): return -1
    prev = -1,-1
    curr = y,x
    # seen = set()
    count = 0
    loop = True
    while curr not in seen:
        y,x = curr
        seen.add(curr)
        count += 1
        e = get(data,y,x)
        if e == '#': return -1
        elif e == '.': loop = False
        else: prev,curr = curr,next(p for p in neighbours(e,y,x) if p != prev)
    return count if loop else 0

pathLen = sum(1 for e in flatten(data) if e != '#')

def find(data, prev):
    seen = set([prev])
    y,x = prev
    while data[y][x] != '.':
        if data[y][x] == '#': print('BAAd'); return None
        # if x == 0 and y == 0: return None
        nxt = next((e for e in neighbours(data[y][x],y,x) if isIn(*e) and e != prev), None)
        if not nxt: print('yooo'); return None
        if nxt in seen: return None
        prev,(y,x) = (y,x),nxt
    return y,x


from itertools import chain

def checkAll(data, it):
    seen = set()
    for y,x in it:
        val = validate(data, y, x, seen)
        if val == pathLen: return True
        if val != 0: return False
    return None

def backtracking(data, prev, dep=0):
    yx = find(data, prev)
    if yx == None: raise 'Fuck you'
    y,x = yx
    print(dep)
    for c in validOn(data,y,x):
        dataCopy = [r[:] for r in data]
        dataCopy[y][x] = c

        fill = deterministicFill(dataCopy, ((y2,x2) for y2,x2 in fourNeighbours(y,x) if isIn(y2,x2)))
        if fill is None: continue

        check = checkAll(dataCopy, chain([(y,x)], fill))
        if check == True: return dataCopy
        if check == False: continue

        sol = backtracking(dataCopy, (y,x), dep+1)
        if sol: return sol
    return None


bt = backtracking(data, (0,0))
assert(bt and 'Must find solution')
print('Part 2:', calcTime(bt))
