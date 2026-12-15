from aoc import *

data = read(10)

def apply(data):
    tmp = ''
    count = 1
    lc = data[0]
    for c in data[1:]:
        if c == lc: count += 1
        else:
            tmp += str(count)+lc
            lc = c
            count = 1
    return tmp + str(count)+lc

for _ in range(40): data = apply(data)
print('Part 1:', len(data))
for _ in range(10): data = apply(data)
print('Part 2:', len(data))
