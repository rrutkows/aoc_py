from util import data, runner

D = [-1, -1j, 1, 1j]

T = {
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

def _deduce(c: complex, grid: dict[complex, str]):
    return None

def solve(input: str):
    grid = { x + y * 1j: c for (y, line) in enumerate(input.splitlines()) for (x, c) in enumerate(line) }
    print(grid)
    return 0

if __name__ == "__main__":
    input = data.get_input(2026, 9)
    input = '''...#..
......
F...F.
L..7..
......
...#..'''
    runner.run(lambda: solve(input))
