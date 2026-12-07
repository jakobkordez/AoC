from aoc import *
from collections import defaultdict, deque, Counter
from itertools import chain

data = read(7, ['\n', ' '])

def parseCoord(s): return tuple(map(int,s.split(',')))

pos = dict() # node : pos
delt = dict() # A,B: delta
bw = set() # A - node - B
nodes = set()

for inst in data:
    nodes.add(inst[0])
    if inst[2] == 'at': pos[inst[0]] = parseCoord(inst[3])
    elif inst[2] == 'between':
        a,c = sorted((inst[3], inst[5]))
        bw.add((a, inst[0], c))
        nodes.add(inst[3])
        nodes.add(inst[5])
    else:
        x,y = parseCoord(inst[2])
        delt[(inst[0], inst[-1])] = (x,y)
        delt[(inst[-1], inst[0])] = (-x,-y)
        nodes.add(inst[-1])

done = False
while not done:
    done = True

#     for a1,b1 in delt:
#         for a2,b2 in delt:
#             if b1 == a2 and b2 != a1:
#                 x1,y1 = delt[(a1,b1)]
#                 x2,y2 = delt[(a2,b2)]
#                 x,y = x1+x2,y1+y2
#                 delt[(a1,b2)] = x,y
#                 delt[(b2,a1)] = -x,-y
#                 del delt[(a1,b1)]
#                 del delt[(b1,a1)]
#                 del delt[(a2,b2)]
#                 del delt[(b2,a2)]
#                 done = False
#                 break
#         else: continue
#         break

#     if not done:
#         continue
    
    bwcpy = list(bw)
    for a1,b1,c1 in bwcpy:
        for a2,b2,c2 in bwcpy:
            if b1 != b2 and a1 == a2 and c1 == c2 and (b1,b2) not in delt:
                delt[(b1,b2)] = delt[(b2,b1)] = 0,0
                # bw.remove((a1,b1,c1))
                # bw.remove((a2,b2,c2))
                done = False
            if b1 == b2:
                cnt = Counter((a1,a2,c1,c2))
                if Counter(cnt.values())[2] == 1:
                    a,c = sorted(k for k,v in cnt.items() if v==1)
                    if (a,b1,c) not in bw:
                        bw.add((a,b1,c))
                        # bw.remove((a1,b1,c1))
                        # bw.remove((a2,b2,c2))
                        done = False
            if (b1,b2) not in delt:
                if (a1,a2) in delt and (c1,c2) in delt and delt[(a1,a2)] == delt[(c1,c2)]:
                    delt[(b1,b2)] = delt[(a1,a2)]
                    delt[(b2,b1)] = delt[(a2,a1)]
                    # bw.remove((a1,b1,c1))
                    # bw.remove((a2,b2,c2))
                    # del delt[(a1,a2)]
                    # del delt[(c1,c2)]
                    done = False
                if (a1,c2) in delt and (c1,a2) in delt and delt[(a1,c2)] == delt[(c1,a2)]:
                    delt[(b1,b2)] = delt[(a1,c2)]
                    delt[(b2,b1)] = delt[(c2,a1)]
                    # bw.remove((a1,b1,c1))
                    # bw.remove((a2,b2,c2))
                    # del delt[(a1,c2)]
                    # del delt[(c1,a2)]
                    done = False
        
    print('A', len(bw))


lastPos = 0
while len(pos) != lastPos:
    lastPos = len(pos)
    for (a,b),(x,y) in delt.items():
        if a in pos and b not in pos:
            ax,ay = pos[a]
            pos[b] = ax+x,ay+y
    for a,b,c in bw:
        if a in pos and b not in pos and c in pos:
            ax,ay = pos[a]
            cx,cy = pos[c]
            pos[b] = (ax+cx)//2,(ay+cy)//2
        elif a in pos and b in pos and c not in pos:
            ax,ay = pos[a]
            bx,by = pos[b]
            pos[c] = 2*bx-ax,2*by-ay
        elif a not in pos and b in pos and c in pos:
            bx,by = pos[b]
            cx,cy = pos[c]
            pos[a] = 2*bx-cx,2*by-cy
    
    for a,b,c in chain(bw,map(reversed,bw)):
        if a in pos and b not in pos and c not in pos:
            ax,ay = pos[a]
            if (b,c) in delt:
                print('Yippie 1')
                x,y = delt[(b,c)]
                pos[b] = ax+x,ay+y

    chains = deque()
    for a,b,c in chain(bw,map(reversed,bw)):
        if a in pos and b not in pos and c not in pos: chains.append([a,b,c])
    while chains:
        stk = chains.popleft()
        if stk[0] == 'BV': print(stk)
        for a,b,c in chain(bw,map(reversed,bw)):
            if a == stk[-2] and b == stk[-1]:
                if c not in pos:
                    print('Longer 2')
                    chains.append([*stk,c])
                else:
                    print('Yippee 2')

i = 0
mx,my = map(min,zip(*pos.values()))
with open('out.txt', 'w') as f:
    f.write('graph g{\n')
    for node in nodes:
        f.write(node)
        if node in pos: f.write(' [style=filled fillcolor=green]')
        if node == 'X' or node == 'SHOVEL': f.write(' [style=filled fillcolor=red]')
        f.write('\n')
    for a,b,c in bw:
        col = ['darkorchid3', 'blue', 'darkolivegreen4', 'firebrick3', 'darkgoldenrod3'][i%5]
        f.write(f'{a} -- {b} -- {c} [color={col}]\n')
        i += 1
    done= set()
    for a,b in delt:
        if (b,a) in done: continue
        f.write(f'{a} -- {b}\n')
        done.add((a,b))

    f.write('}')

print(len(pos))
sx,sy = pos['SHOVEL']
print(f'Part 1: {sx},{sy}')
if 'X' in pos:
    xx,xy = pos['X']
    print(f'Part 2: {xx},{xy}')
