from aoc import *
from intcode import *
import re

program = readProgram(25)

c = Computer(program)
items = []

def solveSecurity():
    for it in items:
        c.feedAscii('drop '+it)
        c.ghost()
    def rec(i=0):
        if i >= len(items):
            c.feedAscii('west')
            m = re.findall(r'heavier|lighter|\d+', c.robAscii())[0]
            if m == 'heavier': return 1
            if m == 'lighter': return -1
            return int(m)
        r = rec(i+1)
        if r > 1: return r
        it = items[i]
        c.feedAscii('take '+it)
        c.ghost()
        r = rec(i+1)
        c.feedAscii('drop '+it)
        c.ghost()
        return r
    return rec()

    

def explore(prev=''):
    s = c.robAscii().strip()
    assert(s.count('==') == 2)
    roomName = s.split('==')[1].strip()
    if roomName == 'Security Checkpoint': return solveSecurity()
    
    it = s.split('\n\n')[2]
    if it.startswith('Items'):
        it = it.split('\n')[1:][0][2:]
        if it not in ('molten lava','photons','giant electromagnet','infinite loop','escape pod'):
            c.feedAscii('take '+it)
            items.append(it)
        c.ghost()
    for dir,rev in [('north','south'),('south','north'),('east','west'),('west','east')]:
        if f'- {dir}' not in s or prev == rev: continue
        c.feedAscii(dir)
        r = explore(dir)
        if r: return r
        c.feedAscii(rev)
        c.ghost()

print('Part 1:', explore())
