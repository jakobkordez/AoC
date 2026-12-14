from aoc import *
import re
import numpy as np

data = read(3, ['\n', re.compile(r'\d+'), int])

p = np.zeros((1000,1000), dtype=np.int32)
for _,x,y,w,h in data: p[y:y+h,x:x+w] += 1

print('Part 1:', np.count_nonzero(p > 1))
print('Part 2:', next(i for i,x,y,w,h in data if np.all(p[y:y+h,x:x+w] == 1)))