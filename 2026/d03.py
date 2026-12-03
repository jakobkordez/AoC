from aoc import *
import numpy as np

data = read(3, ['\n',list])
data = np.pad(np.array(data)=='#', (0,len(data)))
pt = np.argwhere(data)

p1 = p2 = 0
for i,a in enumerate(pt):
    b = pt[i+1:]
    dyx = (b - a)[:,::-1] * [1,-1]
    r = data[*(dyx + a).T] & data[*(dyx + b).T]
    p1 += np.count_nonzero(r & (dyx[:,0] == 0))
    p2 += np.count_nonzero(r)
print('Part 1:', p1)
print('Part 2:', p2//2)