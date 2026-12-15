from aoc import *
import re
import numpy as np

data = read(6, ['\n', re.compile(r'on|off|toggle|\d+'), lambda x: int(x) if x.isdecimal() else x])

p = np.zeros((1000,1000), dtype=np.bool)
for cmd,ax,ay,bx,by in data:
    if cmd == 'toggle': p[ay:by+1,ax:bx+1] ^= True
    elif cmd == 'on': p[ay:by+1,ax:bx+1] = True
    elif cmd == 'off': p[ay:by+1,ax:bx+1] = False

print('Part 1:', np.count_nonzero(p))


p = np.zeros((1000,1000), dtype=np.int32)
for cmd,ax,ay,bx,by in data:
    if cmd == 'toggle': p[ay:by+1,ax:bx+1] += 2
    elif cmd == 'on': p[ay:by+1,ax:bx+1] += 1
    elif cmd == 'off': p[ay:by+1,ax:bx+1] = (p[ay:by+1,ax:bx+1]-1).clip(0)

print('Part 2:', np.sum(p))