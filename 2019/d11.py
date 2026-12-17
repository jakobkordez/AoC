from aoc import *
from collections import defaultdict

program = read(11, [',', int])


def parseParams(data: list[int], i: int, n: int, rel: int) -> list[int]:
    params = []
    t = data[i] // 100
    for x in range(n):
        a = i + x + 1
        if t % 10 == 0:
            a = data[a]
        if t % 10 == 2:
            a = rel + data[a]
        params.append(a)
        t //= 10
    return params


def run(inputs: list[int]):
    data = program + [0] * 100000
    i = 0
    rel = 0

    while True:
        opcode = data[i] % 100
        if opcode == 1:
            a, b, c = parseParams(data, i, 3, rel)
            data[c] = data[a] + data[b]
            i += 4
        elif opcode == 2:
            a, b, c = parseParams(data, i, 3, rel)
            data[c] = data[a] * data[b]
            i += 4
        elif opcode == 3:
            (a,) = parseParams(data, i, 1, rel)
            data[a] = inputs.pop(0)
            i += 2
        elif opcode == 4:
            (a,) = parseParams(data, i, 1, rel)
            yield data[a]
            i += 2
        elif opcode == 5:
            a, b = parseParams(data, i, 2, rel)
            if data[a] != 0:
                i = data[b]
            else:
                i += 3
        elif opcode == 6:
            a, b = parseParams(data, i, 2, rel)
            if data[a] == 0:
                i = data[b]
            else:
                i += 3
        elif opcode == 7:
            a, b, c = parseParams(data, i, 3, rel)
            data[c] = 1 if data[a] < data[b] else 0
            i += 4
        elif opcode == 8:
            a, b, c = parseParams(data, i, 3, rel)
            data[c] = 1 if data[a] == data[b] else 0
            i += 4
        elif opcode == 9:
            (a,) = parseParams(data, i, 1, rel)
            rel += data[a]
            i += 2
        elif opcode == 99:
            return
        else:
            raise Exception("Invalid instruction", data[i])


def solve(startColor):
    arr = [startColor]
    mp = defaultdict(int)
    y = x = 0
    dy,dx = -1,0
    robot = run(arr)
    while True:
        nxt = next(robot, None)
        if nxt == None: break
        mp[(y,x)] = nxt
        nxt = next(robot)
        if nxt == 0: dy,dx = -dx,dy
        else: dy,dx = dx,-dy
        x += dx
        y += dy
        arr.append(mp[(y,x)])
    return mp

print('Part 1:', len(solve(0)))

print('Part 2:')
p2 = solve(1)
miny,minx = map(min,zip(*p2))
maxy,maxx = map(max,zip(*p2))
for y in range(miny,maxy+1):
    print(' '.join(' #'[p2[(y,x)]] for x in range(minx,maxx+1)))
