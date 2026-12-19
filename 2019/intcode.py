from collections import deque
from aoc import read

class Computer:
    def __init__(self, program, inputQueue=[], run=True):
        self.mem = program + [0] * 100000
        self.inputQueue = deque(inputQueue)
        self.outputQueue = deque()
        self._isDone = False
        self.i = self.rel = 0
        if run: self.run()

    def feed(self, *values: int, run=True):
        self.inputQueue.extend(values)
        if run: self.run()

    def feedAscii(self, string: str, run=True, newLine=True):
        if newLine: string += '\n'
        self.inputQueue.extend(string.encode('ascii'))
        if run: self.run()

    def steal(self) -> int:
        return self.outputQueue.popleft()

    def hasOutput(self) -> bool:
        return len(self.outputQueue) > 0

    def rob(self, n: int = None) -> list[int]:
        if n != None:
            return [self.steal() for _ in range(n)]
        else:
            ret = list(self.outputQueue)
            self.outputQueue.clear()
            return ret

    def robAscii(self) -> str:
        ret = bytes(self.outputQueue).decode('ascii')
        self.outputQueue.clear()
        return ret

    def ghost(self):
        self.outputQueue.clear()

    def feedAndSteal(self, value: int) -> int:
        self.feed(value)
        return self.steal()

    def last(self) -> int:
        return self.outputQueue[-1]

    def isDone(self) -> bool:
        return self._isDone and len(self.outputQueue) == 0

    def _parseParams(self, n) -> list[int]:
        params = []
        t = self.mem[self.i] // 100
        for x in range(n):
            a = self.i + x + 1
            if t % 10 == 2: params.append(self.rel + self.mem[a])
            elif t % 10 == 0:params.append(self.mem[a])
            else: params.append(a)
            t //= 10
        return params

    def _canRun(self):
        if self._isDone: return False
        if len(self.inputQueue) == 0 and self.mem[self.i] % 100 == 3: return False
        return True

    def run(self):
        while self._canRun():
            opcode = self.mem[self.i] % 100
            if opcode == 1:
                a, b, c = self._parseParams(3)
                self.mem[c] = self.mem[a] + self.mem[b]
                self.i += 4
            elif opcode == 2:
                a, b, c = self._parseParams(3)
                self.mem[c] = self.mem[a] * self.mem[b]
                self.i += 4
            elif opcode == 3:
                (a,) = self._parseParams(1)
                self.mem[a] = self.inputQueue.popleft()
                self.i += 2
            elif opcode == 4:
                (a,) = self._parseParams(1)
                self.outputQueue.append(self.mem[a])
                self.i += 2
            elif opcode == 5:
                a, b = self._parseParams(2)
                if self.mem[a] != 0:
                    self.i = self.mem[b]
                else:
                    self.i += 3
            elif opcode == 6:
                a, b = self._parseParams(2)
                if self.mem[a] == 0:
                    self.i = self.mem[b]
                else:
                    self.i += 3
            elif opcode == 7:
                a, b, c = self._parseParams(3)
                self.mem[c] = 1 if self.mem[a] < self.mem[b] else 0
                self.i += 4
            elif opcode == 8:
                a, b, c = self._parseParams(3)
                self.mem[c] = 1 if self.mem[a] == self.mem[b] else 0
                self.i += 4
            elif opcode == 9:
                (a,) = self._parseParams(1)
                self.rel += self.mem[a]
                self.i += 2
            elif opcode == 99:
                self._isDone = True
            else:
                raise Exception("Invalid instruction", self.mem[self.i])

def readProgram(day) -> list[int]: return read(day, [',', int])
