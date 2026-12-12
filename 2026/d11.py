from collections import defaultdict
from math import inf

from util import data, runner

ITEM = 2026

def solve01(input: str):
    acc = ITEM
    for line in input.splitlines():
        parts = line.split()
        if len(parts) == 9:
            treshold = int(parts[8])
            if parts[7] == '<':
                if acc >= treshold:
                    continue
            elif acc <= treshold:
                continue
        if parts[2] == 'acc':
            acc += int(parts[4])
        else:
            acc = int(parts[2]) - acc
    return acc

def solve02(input: str):
    ranges = {(-inf, inf): 1}
    for line in input.splitlines():
        parts = line.split()
        if len(parts) == 9:
            treshold = int(parts[8])
            do, dont = defaultdict(int), defaultdict(int)
            for (s, e), count in ranges.items():
                if parts[7] == '<':
                    if s >= treshold:
                        dont[(s, e)] += count
                    elif e < treshold:
                        do[(s, e)] += count
                    else:
                        do[(s, treshold - 1)] += count
                        dont[(treshold, e)] += count
                else:
                    if e <= treshold:
                        dont[(s, e)] += count
                    elif s > treshold:
                        do[(s, e)] += count
                    else:
                        do[(treshold + 1, e)] += count
                        dont[(s, treshold)] += count
        else:
            do, dont = ranges, dict()

        if parts[2] == 'acc':
            arg = int(parts[4])
            ranges = defaultdict(int, (((s + arg, e + arg), count) for (s, e), count in do.items()))
        else:
            arg = int(parts[2])
            ranges = defaultdict(int, (((arg - e, arg - s), count) for (s, e), count in do.items()))

        for (s, e), count in dont.items():
            ranges[(s, e)] += count

    return sum(count for (s, e), count in ranges.items() if s <= ITEM and e >= ITEM)

if __name__ == "__main__":
    input = data.get_input(2026, 11)
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))