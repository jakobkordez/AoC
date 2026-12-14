from aoc import *
import re
from collections import Counter
from itertools import chain
from heapq import nlargest

def maybeInt(e: str): return int(e) if e.isdecimal() else e

data = read(4, ['\n', re.compile(r'\w+'), maybeInt])

def checksum(e):
    c = Counter(chain(*e))
    return ''.join(nlargest(5, c, key=lambda k: (c.get(k),-ord(k))))

print('Part 1:', sum(i for *e,i,c in data if checksum(e)==c))

def shift(w,n): return ''.join(chr((ord(c)-97+n)%26+97) for c in w)

print('Part 2:', next(i for w,*_,i,_ in data if shift(w,i)=='northpole'))
