from collections import defaultdict

from util import data, runner

def solve(input: str):
    instructions = defaultdict(set)
    indices = {}
    i = 0
    n = 0 # rows - equation count
    for line in input.splitlines():
        key, instr = line.split(' is ')
        if key not in indices:
            indices[key], i = i, i + 1
        if instr.find('from') > 0:
            other = instr.split(' from ')[1]
            if other not in indices:
                indices[other], i = i, i + 1
        elif instr.startswith('between'):
            other1, other2 = instr[8:].split(' and ')
            if other1 not in indices:
                indices[other1], i = i, i + 1
            if other2 not in indices:
                indices[other2], i = i, i + 1
        instructions[key].add(instr)
        n += 1

    # build n x (m+1) augmented matrix representing the system of equations
    m = len(indices) # columns - variable count
    matrix = [[0] * (m + 1) for _ in range(n)]
    r = 0
    for key, instrs in instructions.items():
        for instr in instrs:
            if instr.startswith('at'):
                x, y = map(int, instr[3:].split(','))
                matrix[r][indices[key]] = 1
                matrix[r][m] = x + y * 1j
            if instr.find('from') > 0:
                d, other = instr.split(' from ')
                matrix[r][indices[key]] = 1
                matrix[r][indices[other]] = -1
                dx, dy = map(int, d.split(','))
                matrix[r][m] = dx + dy * 1j
            if instr.startswith('between'):
                other1, other2 = instr[8:].split(' and ')
                matrix[r][indices[key]] = 2
                matrix[r][indices[other1]] = -1
                matrix[r][indices[other2]] = -1
            r += 1

    # Gaussian elimination to row echelon form
    r, c = 0, 0
    while r < n and c < m:
        r_max = r
        v_max = abs(matrix[r][c])
        for i in range(r + 1, n):
            if abs(matrix[i][c]) > v_max:
                r_max = i
                v_max = abs(matrix[i][c])
        if v_max == 0:
            c += 1
            continue
        if r_max != r:
            matrix[r], matrix[r_max] = matrix[r_max], matrix[r]
        for i in range(r + 1, n):
            factor = matrix[i][c] / matrix[r][c]
            if factor != 0:
                matrix[i] = [matrix[i][j] - factor * matrix[r][j] for j in range(m + 1)]
        r += 1
        c += 1

    # Traverse back over the row echelon form
    p1, p2 = 0j, 0j
    r, c = n - 1, m - 1
    while r >= 0 and c >= 0:
        non_zero_c = next((cc for cc in range(c, -1, -1) if matrix[r][cc] != 0), -1)
        if (non_zero_c == -1):
            r -= 1
            continue

        c = non_zero_c

        result = matrix[r][m] / matrix[r][c]
        if c == indices['SHOVEL']:
            p1 = result
        elif 'X' in indices and c == indices['X']:
            p2 = result

        # Substitute the result into the rows above
        for i in range(r):
            matrix[i][m] -= matrix[i][c] * result
            matrix[i][c] = 0

        r -= 1
        c -= 1
    return (f'{p1.real:g},{p1.imag:g}', f'{p2.real:g},{p2.imag:g}')

if __name__ == "__main__":
    input = data.get_input(2026, 7)
    runner.run(lambda: solve(input))
