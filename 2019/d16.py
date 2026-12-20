from aoc import *
import numpy as np
from functools import cache

data = read(16, [list, int])
N = len(data)
BASE = [0, 1, 0, -1]

m = np.array([[BASE[(i//y)%4] for i in range(1,N+1)] for y in range(1,N+1)], dtype=np.int32)

p = np.array(data, dtype=np.int32)
for _ in range(100): p = np.abs(np.sum(p*m, axis=1))%10
print('Part 1:', ''.join(map(str,p[:8])))


NN = N*10000                           # 6_500_000
OF = int(''.join(map(str,data[:7])))   # 5_979_187
assert(2*OF >= NN)

p = np.array([data[i%N] for i in range(OF,NN)], dtype=np.int32)
for _ in range(100): p = np.cumsum(p[::-1])[::-1] % 10
print('Part 2:', ''.join(map(str,p[:8])))
