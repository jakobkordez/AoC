from aoc import *
from collections import deque
from heapq import heappush, heappop, heapify

class Edge:
    def __init__(self, target:Node, req: set[str], dist: int):
        self.target = target
        self.req = req
        self.dist = dist

class Node:
    nodes: dict[str,list[Node]] = {}

    @staticmethod
    def getNode(ch, new=False):
        n = Node.nodes.get(ch, [])
        if not n: Node.nodes[ch] = n
        if not n or new: n.append(Node(ch))
        return n[-1]
    
    def __init__(self, ch: str):
        self.ch = ch
        self.edges: list[Edge] = []

    def addEdge(self, t: str, req: str, dist: int):
        self.edges.append(Edge(Node.getNode(t), set(req), dist))

    def __lt__(self, other):
        return self.ch < other.ch

    def __hash__(self):
        return self.ch.__hash__()


data = read(18, ['\n', list])
h,w = len(data),len(data[0])

def solve(data):
    for sy in range(h):
        for sx in range(w):
            if not ('a' <= data[sy][sx] <= 'z' or data[sy][sx] == '@'): continue
            a = Node.getNode(data[sy][sx], data[sy][sx] == '@')
            q = deque([(sy,sx,'',0)])
            seen = set()
            while q:
                y,x,req,d = q.popleft()
                if (y,x) in seen: continue
                seen.add((y,x))
                if d != 0 and 'a' <= data[y][x] <= 'z': a.addEdge(data[y][x], req, d)
                elif 'A' <= data[y][x] <= 'Z': req += data[y][x].lower()
                for ny,nx in fourNeighbours(y,x):
                    if data[ny][nx] != '#' and (ny,nx) not in seen: q.append((ny,nx,req,d+1))

    sss = set()
    q = [(0,frozenset(),frozenset(Node.nodes['@']))]
    while q:
        dist,seen,nodes = heappop(q)
        if (seen,nodes) in sss: continue
        sss.add((seen,nodes))
        if len(seen) == len(Node.nodes)-1: return dist
        for node in nodes:
            for edge in node.edges:
                if edge.target.ch in seen: continue
                if not all(r in seen for r in edge.req): continue
                heappush(q, (dist+edge.dist,seen|{edge.target.ch},nodes-{node}|{edge.target}))


print('Part 1:', solve(data))

y,x = next((y,x) for y in range(h) for x in range(w) if data[y][x] == '@')
for dy,dx in EIGHT_NEIGHBOURS:
    data[y+dy][x+dx] = '@' if abs(dy)+abs(dx)==2 else '#'
Node.nodes = {}
print('Part 2:', solve(data))
