from aoc import *

data = read(1, ['\n', int])

print('Part 1:', sum(data))

seen = {f:=0}
while True:
    for e in data:
        f += e
        if f in seen: break
        seen.add(f)
    else: continue
    break
print('Part 2:', f)