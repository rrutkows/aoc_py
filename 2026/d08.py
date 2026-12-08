import math

from util import data, runner

def solve(input: str, offset: int):
    parameters = [line.split(': ')[1] for line in input.splitlines()]
    text = parameters[0]
    start = int(parameters[1]) + offset
    length = int(parameters[2])
    password = ''
    for i in range(length):
        current = start + i # current is counted from 1
        while current > len(text):
            # len(text) + 1 + 2 + ... + n > current
            # len(text) + (n + 1) * n / 2 > current
            # n^2 + n + 2 * (len(text) - current) > 0
            a, b, c = 1, 1, 2 * (len(text) - current)
            n = math.ceil((-b + (b**2 - 4 * a * c)**0.5)/(2 * a))
            length_at_current = len(text) + n * (n + 1) // 2
            current = n + length_at_current - current
        password += text[current - 1]
    return password

if __name__ == "__main__":
    input = data.get_input(2026, 8)
    runner.run(lambda: solve(input, 0))
    runner.run(lambda: solve(input, 100000000000000))