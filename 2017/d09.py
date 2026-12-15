from aoc import *

data = read(9)

p1 = p2 = 0
dep = 0
garbo = False
i = 0
n = len(data)
while i < n:
    if data[i] == '!':
        i += 2
        continue
    if garbo:
        if data[i] == '>': garbo = False
        else: p2 += 1
        i += 1
        continue
    if data[i] == '{':
        dep += 1
        p1 += dep
    elif data[i] == '}':
        dep -= 1
    elif data[i] == '<':
        garbo = True
    i += 1
print('Part 1:', p1)
print('Part 2:', p2)