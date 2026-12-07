from aoc import *
from collections import defaultdict

data = read(7, ['\n', ' '])

def parseCoord(s): return tuple(map(int,s.split(',')))

pos = dict() # node : pos
delt = defaultdict(list) # A: B+delta
bw = list() # A - node - B
nodes = set()

for inst in data:
    nodes.add(inst[0])
    if inst[2] == 'at': pos[inst[0]] = parseCoord(inst[3])
    elif inst[2] == 'between':
        bw.append((inst[3], inst[0], inst[5]))
        nodes.add(inst[3])
        nodes.add(inst[5])
    else:
        x,y = parseCoord(inst[2])
        delt[inst[0]].append((inst[-1],x,y))
        delt[inst[-1]].append((inst[0],-x,-y))
        nodes.add(inst[-1])

lastPos = 0
while len(pos) != lastPos:
    lastPos = len(pos)
    for node in nodes:
        if node in pos: continue
        if node not in delt: continue
        for b,x,y in delt[node]:
            if b in pos:
                bx,by = pos[b]
                pos[node] = bx+x,by+y
                break
    for a,b,c in (e for e in bw if sum(n in pos for n in e)==2):
        if a in pos and c in pos:
            ax,ay = pos[a]
            cx,cy = pos[c]
            pos[b] = (ax+cx)//2,(ay+cy)//2
        elif a in pos and b in pos:
            ax,ay = pos[a]
            bx,by = pos[b]
            pos[c] = 2*bx-ax,2*by-ay
        else:
            bx,by = pos[b]
            cx,cy = pos[c]
            pos[a] = 2*bx-cx,2*by-cy

sx,sy = pos['SHOVEL']
print(f'Part 1: {sx},{sy}')
