from collections import deque
from itertools import count

from util import data, runner

T = '|-F7LJ'

D = [-1, -1j, 1, 1j]

xT = {
    '|': (-1j, 1j),
    '-': (-1, 1),
    'F': (1j, 1),
    '7': (-1, 1j),
    'L': (-1j, 1),
    'J': (-1j, -1)
}

EXITS = {
    -1: { '-', '7', 'J' },
    1: { '-', 'F', 'L' },
    -1j: { '|', 'L', 'J' },
    1j: { '|', '7', 'F' }
}

TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def _deduce(c: complex, grid: dict[complex, str]):
    open = []
    forced = []
    blocked = []
    for d in D:
        if c + d not in grid:
            blocked.append(d)
        elif grid[c + d] == '#':
            blocked.append(d)
        elif grid[c + d] == '.':
            open.append(d)
        elif grid[c + d] in EXITS[-d]:
            forced.append(d)
        else:
            blocked.append(d)
    if len(forced) > 2:
        return []
    return [ t for t in T if all(t not in EXITS[e] for e in blocked) and all(t in EXITS[e] for e in forced) ]

def _measure(grid: dict[complex, str]):
    return sum(TIMES[t] * (1 + 1000 * int(c.real) + int(c.imag)) for (c, t) in grid.items() if t != '.' and t != '#')

def solve(input: str):
    grid = { x + y * 1j: c for (y, line) in enumerate(input.splitlines()) for (x, c) in enumerate(line) }
    q = { c for (c, t) in grid.items() if t == '.' }
    while q:
        c = q.pop()
        t = _deduce(c, grid)
        if len(t) == 1:
            grid[c] = t[0]
            q |= { c + d for d in D if c + d in grid and grid[c + d] == '.' }
    p1 = _measure(grid)

    blocked_count = sum(1 for t in grid.values() if t == '#')

    start = next(iter(c for c, t in grid.items() if t !='.' and t != '#'))
    q = deque([(start, 0, set(), dict())]) # Q el is (coords, entry direction, seen, new traces)
    while q:
        c, entry, seen, traces = q.pop()
        if c == start and len(seen) + blocked_count == len(grid):
            for cc, tt in traces.items():
                grid[cc] = tt
            break
        if grid[c] != '.':
            d = next(iter(d for d in D if d != -entry and grid[c] in EXITS[d]))
            if c + d not in seen:
                q.append((c + d, d, seen | {c + d}, traces))
        else:
            for d in D:
                if (d != -entry
                    and c + d not in seen
                    and c + d in grid
                    and grid[c + d] != '#'
                    and (grid[c + d] == '.' or grid[c + d] in EXITS[-d])
                ):
                    t = next(iter(t for t in T if t in EXITS[d] and t in EXITS[-entry]))
                    q.append((
                        c + d,
                        d,
                        seen | {c + d},
                        traces | { c: t }
                    ))

    p2 = _measure(grid)
    return p1, p2

if __name__ == "__main__":
    input = data.get_input(2026, 9)
    input = '''...#..
......
F...F.
L..7..
......
...#..'''
    runner.run(lambda: solve(input))
