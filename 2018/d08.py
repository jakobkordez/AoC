from aoc import *

data = read(8, [' ', int])

def getMetaSum(i=0):
    ofs = 2
    meta = 0
    val = []
    for _ in range(data[i]):
        a,b,c = getMetaSum(ofs+i)
        ofs += a
        meta += b
        val.append(c)
    dtaMeta = data[i+ofs:i+ofs+data[i+1]]
    meta += sum(dtaMeta)
    return ofs+data[i+1],meta,sum(val[j-1] for j in dtaMeta if j <= len(val)) if data[i] else meta

r = getMetaSum()
print('Part 1:', r[1])
print('Part 2:', r[2])
