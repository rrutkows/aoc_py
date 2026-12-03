from util import data, runner

def solve_slow(input):
    grid = input.splitlines()
    W, H = len(grid[0]), len(grid)
    p1, p2 = 0, 0
    for y in range(H):
        for x in range(W):
            if grid[y][x] == '#':
                for dx in range(1, W):
                    for dy in range(H):
                        if (x + dx in range(W) 
                            and y + dy in range(H)
                            and grid[y + dy][x + dx] == '#'
                            and x + dx - dy in range(W)
                            and y + dy + dx in range(H)
                            and grid[y + dx + dy][x + dx - dy] == '#'
                            and x - dy in range(W)
                            and y + dx in range(H)
                            and grid[y + dx][x - dy] == '#'
                        ):
                            if dy == 0:
                                p1 += 1
                            p2 += 1
    return p1, p2

def solve(input):
    grid = input.splitlines()
    W, H = len(grid[0]), len(grid)
    trees = [(x, y) for y in range(H) for x in range(W) if grid[y][x] == '#']
    pairs = [(trees[i], t) for i in range(len(trees)) for t in trees[i+1:] if t[0] > trees[i][0]]
    p1, p2 = 0, 0
    for (t1, t2) in pairs:
        dx = t2[0] - t1[0]
        dy = t2[1] - t1[1]
        t3 = (t2[0] - dy, t2[1] + dx)
        t4 = (t1[0] - dy, t1[1] + dx)
        if (t3[0] in range(W) and t3[1] in range(H) and grid[t3[1]][t3[0]] == '#' and
            t4[0] in range(W) and t4[1] in range(H) and grid[t4[1]][t4[0]] == '#'
        ):
            if dy == 0:
                p1 += 1
            p2 += 1
    return p1, p2

if __name__ == "__main__":
    input = data.get_input(2026, 3)
    runner.run(lambda: solve(input))
