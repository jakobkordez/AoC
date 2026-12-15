from aoc import *
from functools import reduce

data = read(10)

p = list(range(256))

def swap(a,b): p[a%256],p[b%256]=p[b%256],p[a%256]

pos = ss = 0

def round(data):
    global pos, ss
    for e in data:
        for i in range(e//2):
            swap(pos+i,pos+e-1-i)
        pos += e+ss
        ss += 1

round(split(data, [',', int]))
print('Part 1:', p[0]*p[1])

p = list(range(256))
data = [*map(int,data.encode()), 17, 31, 73, 47, 23]
pos = ss = 0
for _ in range(64): round(data)

print('Part 2:', ''.join(f'{reduce(lambda a,b: a^b, p[i:i+16]):02x}' for i in range(0,256,16)))
