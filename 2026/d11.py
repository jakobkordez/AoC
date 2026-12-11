from aoc import *

data = read(11, ['\n', ' '])

acc = 2026
for inst in data:
    if len(inst) > 5:
        op = inst[7]
        n = int(inst[8])
        if op == '<' and acc >= n: continue
        elif op == '>' and acc <= n: continue
    if inst[3] == '+':
        acc += int(inst[4])
    else:
        acc = int(inst[2]) - acc
print('Part 1:', acc)


def merge(acc):
    acc = sorted(acc)
    nxt = [acc[0]]
    for a,b in acc[1:]:
        pa,pb = nxt[-1]
        if a-1 <= pb: nxt[-1] = pa,b
        else: nxt.append((a,b))
    return nxt


acc = [(2026,2026)]
for inst in reversed(data):
    i += 1
    if inst[3] == '-':
        n = int(inst[2])
        acc2 = {(n-b,n-a) for a,b in acc}
    else:
        n = int(inst[4])
        acc2 = {(a-n,b-n) for a,b in acc}
    if len(inst) > 5:
        op = inst[7]
        n = int(inst[8])
        if op == '<':
            acc = [*((max(a,n),b) for a,b in acc if b >= n), *((a,min(b,n-1)) for a,b in acc2 if a < n)]
        else:
            acc = [*((a,min(b,n)) for a,b in acc if a <= n), *((max(a,n+1),b) for a,b in acc2 if b > n)]
    else:
        acc = acc2
    acc = merge(acc)
print('Part 2:', sum(b-a+1 for a,b in acc))
