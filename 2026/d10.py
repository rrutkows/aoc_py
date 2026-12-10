from collections import deque
from itertools import count
import heapq
from math import prod

from util import data, runner

D = [-1, -1j, 1, 1j]

def _parse(region: str) -> tuple[dict[complex, str], list[complex], list[complex]]:
    grid = dict()
    robots = []
    shelters = []
    for y, line in enumerate(region.splitlines()):
        for x, c in enumerate(line):
            if c == '@':
                robots.append(x + y * 1j)
                c = '.'
            if c == 'S':
                shelters.append(x + y * 1j)
            grid[x + y * 1j] = c
    return grid, robots, shelters

def _solve01(region: str):
    grid, robots, _ = _parse(region)
    all_steps = 0
    for start in robots:
        q = deque([(start, 0)]) # Q el is (coords, steps)
        visited = { start }
        while q:
            c, steps = q.popleft()
            if grid[c] == 'S':
                all_steps += steps
                break
            for d in D:
                if (c + d in grid
                    and c + d not in visited
                    and grid[c + d] != '#'
                ):
                    visited.add(c + d)
                    q.append((c + d, steps + 1))
    return all_steps

def solve01(input: str):
    regions = input.split('\n\n')
    return prod(_solve01(region) for region in regions)

def _solve02(region: str):
    def h(cs: list[complex]):
        return max(dist[c] for c in cs)

    grid, robots, shelters = _parse(region)

    dist = { s: 0 for s in shelters }
    q = deque(shelters)
    while q:
        c = q.popleft()
        for d in D:
            if c + d in grid and grid[c + d] != '#' and c + d not in dist:
                dist[c + d] = dist[c] + 1
                q.append(c + d)

    start = frozenset(robots)
    q = [(h(robots), 0, start)]
    seen = { start: 0 }
    while q:
        _, steps, cs = heapq.heappop(q)
        if all(grid[c] == 'S' for c in cs):
            return steps
        for d in D:
            if any(c + d in grid and grid[c + d] != '#' for c in cs):
                n = frozenset(c + d if c + d in grid and grid[c + d] != '#' else c for c in cs)
                if n not in seen or seen[n] > steps + 1:
                    score = steps + 1 + h(n)
                    heapq.heappush(q, (score, steps + 1, n))
                    seen[n] = steps + 1
    return 0

def solve02(input: str):
    regions = input.split('\n\n')
    return prod(_solve02(region) for region in regions)

if __name__ == "__main__":
    input = data.get_input(2026, 10)
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))