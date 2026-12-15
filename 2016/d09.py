from aoc import *

data = read(9)

def decompress(data, recursive):
    res = 0
    i = 0
    while i < len(data):
        j = data.find('(', i)
        if j == -1:
            res += len(data)-i
            break
        res += j-i
        k = data.find(')',j)
        a,b = map(int,data[j+1:k].split('x'))
        if recursive: res += b*decompress(data[k+1:k+1+a], True)
        else: res += b*a
        i = k+1+a
    return res
print('Part 1:', decompress(data, False))
print('Part 2:', decompress(data, True))