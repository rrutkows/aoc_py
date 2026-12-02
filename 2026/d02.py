from collections import Counter
from util import data, runner

W = 'roygbv'

def solve01(input):
    distance = 0
    for instr in input.splitlines()[0]:
        next = W.find(instr)
        d = next - distance % len(W)
        if d <= 0:
            d += len(W)
        distance += d
    return distance

def solve02(input):
    distance = 0
    instrs = Counter(input.splitlines()[0])
    while instrs.total() > 0:
        d = len(W)
        i = distance % len(W)
        instr = W[i]
        while instrs[instr] == 0:
            d -= 1
            i = (i - 1) % len(W)
            instr = W[i]
        instrs.subtract(instr)
        distance += d
    return distance

if __name__ == "__main__":
    input = data.get_input(2026, 2)
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))
