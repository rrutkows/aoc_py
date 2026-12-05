from collections import deque
from util import data, runner

def _press(n: int, b: str):
    if b == '[oct]':
        return int(f'{n:o}')
    if b == '[bksp]':
        return n // 10
    if b[:2] == '[*':
        return n * int(b[2])
    if b[:2] == '[/':
        return n // int(b[2])
    if b[2:4] == '->':
        return int(f'{n}'.replace(b[1], b[4]))
    return n * 10 + int(b[1])

def solve(input: str, limit: int = None):
    bs = input.splitlines()[0].split(' ')
    q = deque([(0, 0)]) # Q el is (current, press_count)
    results = set([0])
    while q:
        current, press_count = q.popleft()
        if limit == None or press_count < limit:
            for b in bs:
                next = _press(current, b)
                if next <= 9999 and not next in results:
                    results.add(next)
                    q.append((next, press_count + 1))
    return sum(results)

if __name__ == "__main__":
    input = data.get_input(2026, 5)
    runner.run(lambda: solve(input, 3))
    runner.run(lambda: solve(input))
