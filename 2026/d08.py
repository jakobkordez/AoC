from aoc import *

(_,seed),(_,start),(_,length) = read(8, ['\n', ': '])
start = int(start)
length = int(length)

def fw(n): return n*(n+1)//2
def rev(x): return int((x*2+2)**.5-.5)

def getChar(i):
    if i < len(seed): return seed[i]
    i -= len(seed)
    sec = rev(i)
    return getChar(fw(sec+1)-i-1+sec)

def solve(start, length):
    return ''.join(map(getChar,range(start-1,start-1+length)))


print('Part 1:', solve(start, length))
print('Part 2:', solve(start+10**14, length))
