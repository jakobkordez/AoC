from aoc import *
from intcode import *

program = readProgram(25)

c = Computer(program)

visited = set()
def visit():
    s = ''.join(map(chr,c.rob()))
    roomName = s.split('==')[1].strip()
    if roomName in visited: return
    for dir,rev in [('north','south'),('south','north'),('east','west'),('west','east')]:
        if f'- {dir}' not in s: continue
        c.feedAscii(dir)
        visit()
        c.feedAscii(rev)