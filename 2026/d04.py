from aoc import *

data = read(4, ['\n'])

def solve(p):
    return next(ln for ln in range(1,len(p)+1) if all(len(set(filter(str.isalpha,p[of::ln])))<2 for of in range(ln)))

print('Part 1:', sum(map(solve,data)))
print('Part 2:', solve(''.join(data)))