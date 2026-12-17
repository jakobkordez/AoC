from aoc import *

program = read(13, [',', int])


def run(inputs: list[int]):
    data = program + [0] * 100000
    data[0] = 2
    i = rel = 0

    def parseParams(n: int) -> list[int]:
        params = []
        t = data[i] // 100
        for x in range(n):
            a = i + x + 1
            if t % 10 == 2: params.append(rel + data[a])
            elif t % 10 == 0:params.append(data[a])
            else: params.append(a)
            t //= 10
        return params

    while True:
        opcode = data[i] % 100
        if opcode == 1:
            a, b, c = parseParams(3)
            data[c] = data[a] + data[b]
            i += 4
        elif opcode == 2:
            a, b, c = parseParams(3)
            data[c] = data[a] * data[b]
            i += 4
        elif opcode == 3:
            (a,) = parseParams(1)
            data[a] = inputs.pop(0)
            i += 2
        elif opcode == 4:
            (a,) = parseParams(1)
            yield data[a]
            i += 2
        elif opcode == 5:
            a, b = parseParams(2)
            if data[a] != 0:
                i = data[b]
            else:
                i += 3
        elif opcode == 6:
            a, b = parseParams(2)
            if data[a] == 0:
                i = data[b]
            else:
                i += 3
        elif opcode == 7:
            a, b, c = parseParams(3)
            data[c] = 1 if data[a] < data[b] else 0
            i += 4
        elif opcode == 8:
            a, b, c = parseParams(3)
            data[c] = 1 if data[a] == data[b] else 0
            i += 4
        elif opcode == 9:
            (a,) = parseParams(1)
            rel += data[a]
            i += 2
        elif opcode == 99:
            return
        else:
            raise Exception("Invalid instruction", data[i])

px = 18
cab = run(arr:=[])
p1 = 0
while True:
    x = next(cab, None)
    if x == None: break
    y = next(cab)
    t = next(cab)
    if x == -1 and y == 0:
        score = t
    else:
        if t == 4: arr.append(clamp(-1,x-px,1))
        elif t == 3: px = x
        elif t == 2: p1 += 1
print('Part 1:', p1)
print('Part 2:', score)