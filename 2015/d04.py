from aoc import *
from hashlib import md5
from itertools import count

data = read(4)

print('Part 1:', next(i for i in count() if md5(f'{data}{i}'.encode()).hexdigest().startswith('00000')))
print('Part 2:', next(i for i in count() if md5(f'{data}{i}'.encode()).hexdigest().startswith('000000')))