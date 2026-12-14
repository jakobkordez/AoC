from aoc import *
import re
from collections import defaultdict
import numpy as np

data = [re.findall(r'\w+', s) for s in sorted(read(4, ['\n']))]

gs = defaultdict(lambda: np.zeros((60,), dtype=np.int32))
for (_,_,_,h,m,*ac),(_,_,_,nh,nm,*_) in zip(data,data[1:]):
    if ac[0] == 'falls': gs[g][int(m):int(nm)] += 1
    elif ac[0] == 'Guard': g = int(ac[1])

g = max(gs, key=lambda i: sum(gs[i]))
print('Part 1:', g*np.argmax(gs[g]))

m = max(range(60), key=lambda m: max(v[m] for v in gs.values()))
print('Part 2:', m*max(gs, key=lambda i: gs[i][m]))