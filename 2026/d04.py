from aoc import *

data = read(4, ['\n'])

def allSame(it):
    f = next(it, None)
    return all(e == f for e in it)

def solve(p):
    return next(ln for ln in range(1,len(p)+1) if all(allSame(e for e in p[of::ln] if e != '?') for of in range(ln)))

print('Part 1:', sum(map(solve,data)))
print('Part 2:', solve(''.join(data)))