from aoc import *

players,lastMarble = map(int,read(9).split()[::6])

class Marble:
    def __init__(self, n, after:Marble|None=None):
        self.n = n
        if after == None:
            prev = self
            next = self
        else:
            prev = after
            next = after.next
        self.prev = prev
        self.next = next
        prev.next = self
        next.prev = self

    def remove(self):
        self.prev.next = self.next
        self.next.prev = self.prev

def solve(lastMarble):
    scores = [0]*players
    player = 0

    curr = Marble(0)
    for marble in range(1,lastMarble+1):
        if marble % 23 == 0:
            for _ in range(7): curr = curr.prev
            scores[player] += marble + curr.n
            curr.remove()
            curr = curr.next
        else:
            curr = Marble(marble, curr.next)
        player = (player+1)%players
    return max(scores)

print('Part 1:', solve(lastMarble))
print('Part 2:', solve(lastMarble*100))