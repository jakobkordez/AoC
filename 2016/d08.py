from aoc import *
import re
import numpy as np

data = read(8, ['\n', re.compile(r'\d+|[a-z]+'), lambda x: int(x) if x.isdecimal() else x])

p = np.zeros((6,50), dtype=np.int8)
for c in data:
    if c[0] == 'rect': p[:c[3],:c[1]] = 1
    elif c[2] == 'y': p[c[3],:] = np.roll(p[c[3],:], c[5])
    else: p[:,c[3]] = np.roll(p[:,c[3]], c[5])

print('Part 1:', np.count_nonzero(p))
print('Part 2:', *(' '.join(' #'[c] for c in r) for r in p), sep='\n')
