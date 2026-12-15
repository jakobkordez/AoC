from aoc import *
import re

data = read(7, ['\n', re.compile(r'\w+')])

def hasABBA(ss):
    return any(s[i]==s[i+3] and s[i+1]==s[i+2] and s[i]!=s[i+1] for s in ss for i in range(len(s)-3))
def find(ss):
    for s in ss:
        for i in range(len(s)-2):
            if s[i]==s[i+2] and s[i]!=s[i+1]:
                yield s[i+1]+s[i]+s[i+1]

print('Part 1:', sum(hasABBA(r[::2]) and not hasABBA(r[1::2]) for r in data))
print('Part 2:', sum(any(bab in e for bab in find(r[::2]) for e in r[1::2]) for r in data))
