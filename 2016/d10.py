from aoc import *
import re
from collections import defaultdict
from math import prod

data = read(10, ['\n', re.compile(r'bot|output|\d+')])

inv = defaultdict(list)
out = defaultdict(list)
rules = dict()
for e in data:
    if len(e) == 3: inv[int(e[2])].append(int(e[0]))
    else: rules[int(e[1])] = e[2],int(e[3]),e[4],int(e[5])

while True:
    bot = next((b for b in inv if len(inv[b])>1), None)
    if bot == None: break
    a,*inv[bot],b = sorted(inv[bot])
    ta,ia,tb,ib = rules[bot]
    if a == 17 and b == 61: print('Part 1:', bot)
    (inv if ta == 'bot' else out)[ia].append(a)
    (inv if tb == 'bot' else out)[ib].append(b)
print('Part 2:', prod(out[i][0] for i in range(3)))