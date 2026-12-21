from os import path
from typing import Callable
from re import Pattern, match

YEAR = 2019


def split(s: str, operation: list):
    if not operation:
        return s
    cop, *operation = operation
    if type(cop) is str:
        ts = s.split(cop)
    elif type(cop) is Pattern:
        ts = cop.findall(s)
    else:
        ts = cop(s)
    if operation:
        return [split(x, operation) for x in ts]
    else:
        return ts


def read(
    name: str | int,
    operations: list[str | Pattern | Callable] = [],
    lstrip: str = "",
    rstrip: str = None,
    download: bool = True,
):
    """
    Reads text file and transforms into specified shape and type

    - `operations`: list of operations to perform on the input
        - `str`: split by `str`
        - `Pattern`: findall by `Pattern`
        - `Callable`: call with input
    - `lstrip`: `str` to lstrip
    - `rstrip`: `str` to rstrip
    - `download`: download input if not found locally
    """

    if type(name) is int:
        name = f"i{name:02d}"
    inpPath = path.join(path.dirname(__file__), f"{name}.txt")

    if download and match(r"^i\d+$", name) and not path.exists(inpPath):
        print("[AoC]: Trying to download input")
        inpData = _downloadInput(int(name[1:]))
        if inpData:
            with open(inpPath, "w") as f:
                f.write(inpData)

    with open(inpPath) as f:
        file = f.read().rstrip(rstrip).lstrip(lstrip)

    return split(file, operations)


def clamp(a: int, x: int, b: int):
    return max(a, min(x, b))


def splitByCount(s: str | list, c: int):
    return [s[i : i + c] for i in range(0, len(s), c)]


def rollSum(arr: list):
    t = 0
    return [(t:=t+e) for e in arr]


def roll(arr: list, n: int):
    return arr[n:] + arr[:n]


FOUR_NEIGHBOURS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
SIX_NEIGHBOURS = [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)]
EIGHT_NEIGHBOURS = [*FOUR_NEIGHBOURS, (1, 1), (1, -1), (-1, 1), (-1, -1)]

def fourNeighbours(y, x): return ((y+dy, x+dx) for dy,dx in FOUR_NEIGHBOURS)
def eightNeighbours(y, x): return ((y+dy, x+dx) for dy,dx in EIGHT_NEIGHBOURS)
def sixNeighbours(z, y, x): return ((z+dz, y+dy, x+dx) for dz,dy,dx in SIX_NEIGHBOURS)

def _downloadInput(day: int):
    import requests

    dirPath = path.dirname(path.dirname(__file__))
    sessionFile = path.join(dirPath, "session.conf")
    if not path.exists(sessionFile):
        print("[AoC]: No session.conf found")
        return

    with open(sessionFile) as f:
        sessionKey = f.read().strip()

    session = requests.Session()
    session.cookies.set("session", sessionKey)
    r = session.get(f"https://adventofcode.com/{YEAR}/day/{day}/input")
    if r.status_code != 200:
        print("[AoC]: Failed to download input", r.status_code)
        return

    return r.text


if __name__ == "__main__":
    import datetime
    import argparse
    import shutil
    import subprocess
    import sys

    parser = argparse.ArgumentParser()
    parser.add_argument("-d", type=int, default=None, required=False)
    args = parser.parse_args()

    if args.d:
        day = args.d
    else:
        day = datetime.datetime.now().day

    pth = path.join(path.dirname(__file__), f"d{day:02d}.py")
    if not path.exists(pth):
        print("[AoC]: Creating new file")
        with open(pth, "w") as f:
            f.write(f"from aoc import *\n\ndata = read({day})")
        subprocess.run([shutil.which("code") or "code", pth])

    with open(pth) as f:
        code = compile(f.read(), pth, "exec")
    try:
        exec(code)
    except Exception as e:
        # Skip this launcher's frame so the traceback starts in the solution file;
        # the default hook keeps Python's colored output
        e = e.with_traceback(e.__traceback__.tb_next)
        sys.excepthook(type(e), e, e.__traceback__)
        sys.exit(1)
