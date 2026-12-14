from util import data, runner
from collections import deque, defaultdict

D = [1, -1, 1j, -1j]

def _parse_grid(grid_str: str):
    return { x + y * 1j: c for y, row in enumerate(grid_str.splitlines()) for x, c in enumerate(row)}

def _fill_zero(grid: dict[complex, str], S: int):
    dists = defaultdict(dict)
    exits = [S//2 * 1j, S//2, S - 1 + S//2 * 1j, S//2 + (S - 1) * 1j]
    for i, start in enumerate(exits[:-1]):
        q = deque([(start, 0)])
        seen = {start}
        while q:
            cur, dist = q.popleft()
            if cur in exits[i + 1:]:
                dists[start][cur] = dist
                dists[cur][start] = dist
            for d in D:
                nxt = cur + d
                if nxt in grid and grid[nxt] == '.' and nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, dist + 1))
    return dists

def _fill(grid: dict[complex, str], W: int, H: int, expanded: dict[tuple[complex, complex], int]):
    dists = defaultdict(dict)
    for c, v in grid.items():
        pass

def solve(input: str):
    parts = input.split('\n\n\n')
    rooms = dict()
    for part in parts:
        room_parts = part.split('\n\n')
        key = room_parts[0].split('"')[1]
        rooms[key] = {
            'r': _parse_grid(room_parts[1]),
            'm': _parse_grid(room_parts[2])
        }

    any_room = next(iter(rooms.values()))
    S = max(int(c.real) for c in any_room['r']) + 1

    expanded = { key: _fill_zero(room['m'], S) for key, room in rooms.items()}
    for key, d in expanded.items():
        print(key, d)

if __name__ == "__main__":
    input = data.get_input(2026, 12)
    runner.run(lambda: solve(input))