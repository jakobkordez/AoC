from aoc import *
from collections import defaultdict
from heapq import heapify, heappop, heappush

data = read(7, ['\n'])

fw = defaultdict(list)
rv = defaultdict(list)
for e in data:
    a,b = e[5],e[36]
    fw[a].append(b)
    rv[b].append(a)

def solve(n):
    threads = []
    done = []
    heapify(q := list(set(fw)-set(rv)))
    while q and len(threads) < n:
        c = heappop(q)
        heappush(threads,(ord(c)-4,c))
    while threads:
        time,c = heappop(threads)
        done.append(c)
        for cand in fw[c]:
            if all(map(done.__contains__, rv[cand])): heappush(q, cand)
        while q and len(threads) < n:
            c = heappop(q)
            heappush(threads, (time+ord(c)-4,c))
    return done, time

print('Part 1:', ''.join(solve(1)[0]))
print('Part 2:', solve(5)[1])
