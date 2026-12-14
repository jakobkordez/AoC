from aoc import *
from hashlib import md5

data = read(5)

def solve():
    i = 0
    s = []
    while len(s) < 8:
        hx = md5(f'{data}{i}'.encode()).hexdigest()
        i += 1
        if hx.startswith('00000'): s.append(hx[5])
    return ''.join(s)

print('Part 1:', solve())

def solve():
    i = 0
    s = ['?']*8
    while '?' in s:
        hx = md5(f'{data}{i}'.encode()).hexdigest()
        i += 1
        if not hx.startswith('00000'): continue
        if not hx[5].isdigit(): continue
        pos = int(hx[5])
        if pos >= 8 or s[pos] != '?': continue
        s[pos] = hx[6]
    return ''.join(s)

print('Part 2:', solve())
