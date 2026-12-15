from aoc import *

data = read(2, ['\n'])

d = 5
r = 0
for row in data:
    for c in row:
        if c == 'U' and d > 3: d -= 3
        elif c == 'D' and d < 7: d += 3
        elif c == 'L' and d%3 != 1: d -= 1
        elif c == 'R' and d%3 != 0: d += 1
    r = r*10 + d
print('Part 1:', r)

kbd={(0,2): "1", (1,1): "2", (1,2): "3", (1,3): "4", (2,0): "5", (2,1): "6", (2,2): "7", (2,3): "8", (2,4): "9", (3,1): "A", (3,2): "B", (3,3): "C", (4,2): "D"}
d = 2,0
r = ''
for row in data:
    for c in row:
        if c == 'U': nd = (d[0]-1,d[1])
        elif c == 'D': nd = (d[0]+1,d[1])
        elif c == 'L': nd = (d[0],d[1]-1)
        elif c == 'R': nd = (d[0],d[1]+1)
        if nd in kbd: d = nd
    r += kbd[d]
print('Part 2:', r)
