from aoc import *

data = tuple(read(6, ['\t', int]))

seen = dict()
i = 0
while data not in seen:
    seen[data] = i
    i += 1
    k = max(range(16), key=lambda k: data[k])
    count = data[k]
    data = list(data)
    data[k] = 0
    for ind in range(k+1,k+1+count): data[ind%16] += 1
    data = tuple(data)

print('Part 1:', i)
print('Part 2:', i-seen[data])