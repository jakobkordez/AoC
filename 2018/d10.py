from aoc import *
import re

data = read(10, ['\n', re.compile(r'-?\d+'), int])

def getY(r): return r[1]
def draw():
    minx,miny,_,_ = map(min,zip(*data))
    maxx,maxy,_,_ = map(max,zip(*data))
    p = [[' ']*(maxx-minx+1) for _ in range(miny,maxy+1)]
    for x,y,_,_ in data: p[y-miny][x-minx] = '#'
    for row in p: print(' '.join(row))

p2 = 0
while max(map(getY,data))-min(map(getY,data)) > 10:
    data = [(x+vx,y+vy,vx,vy) for x,y,vx,vy in data]
    p2 += 1
    # print(max(map(getY,data))-min(map(getY,data)))

print('Part 1:')
draw()
print('Part 2:', p2)