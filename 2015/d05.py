from aoc import *

data = read(5, ['\n'])

print('Part 1:', sum(all(x not in w for x in ['ab','cd','pq','xy']) and any(a==b for a,b in zip(w,w[1:])) and sum(a in 'aeiou' for a in w)>=3 for w in data))
print('Part 2:', sum(any(a==b for a,b in zip(w,w[2:])) and any(w[i:i+2] in w[i+2:] for i in range(len(w)-3)) for w in data))
