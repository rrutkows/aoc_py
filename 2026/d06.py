from collections import Counter, defaultdict, deque

from util import data, runner

def _parse(input: str):
    g = defaultdict(list)
    for line in input.splitlines():
        [left, right] = line.split('-')
        g[left].extend(right.split(','))
        for r in right.split(','):
            g[r].append(left)
    return g

def _how_far(start: str, end: str, g: dict[list]):
    visited = set([start])
    q = deque([(start, 0)]) # Q el is (node, distance)
    while q:
        (current, distance) = q.popleft()
        if current == end:
            return distance
        for next in g[current]:
            if next not in visited:
                visited.add(next)
                q.append((next, distance + 1))
    assert False

def solve01(input: str):
    g = _parse(input)
    q = deque(node for node in g if len(g[node]) == 2) # corners
    visited = set(q)
    last = None
    while q:
        last = q.popleft()
        for next in g[last]:
            if next not in visited:
                visited.add(next)
                q.append(next)
    return last

def solve02(input: str):
    g = _parse(input)
    coords = { '1': (47, 30), '2': (29, 59), '3': (56, 35) }
    xcoords = { '1': (11, 20), '2': (10, 22), '3': (12, 20) }
    candidates = Counter()
    for (start, (x, y)) in coords.items():
        distance = _how_far(start, '2026', g)
        print(distance)
        for d in range(distance + 1):
            next_batch = set([
                (x - d, y - distance + d),
                (x - d, y + distance - d),
                (x + d, y - distance + d),
                (x + d, y + distance - d)
            ])
            candidates.update(next_batch)
    for (foo, bar) in candidates.most_common():
        if bar < 3:
            break
        print(foo)
    return '?'

if __name__ == "__main__":
    input = data.get_input(2026, 6)
    xinput = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))