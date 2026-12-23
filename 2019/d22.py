from aoc import *

data = read(22, ['\n', ' '])

def getPos(card):
    for cmd in data:
        if cmd[1] == 'into': card = (card * -1 - 1)
        elif cmd[1] == 'with': card = (card * int(cmd[-1]))
        else: card = (card - int(cmd[-1]))
    return card

print('Part 1:', getPos(2019)%10007)

ADD = getPos(0)
MULT = getPos(1)-ADD
N = 119315717514047
K = 101741582076661
A = 2020

print('Part 2:', ((pow(MULT,-K,N)*(A*(1-MULT) - ADD) + ADD)*pow(1-MULT,-1,N))%N)
