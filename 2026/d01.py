from collections import Counter
import math
from util import data, runner

def solve01(input):
    most_common = Counter(input.splitlines()).most_common(3)
    return math.prod(int(x[0]) for x in most_common)

def solve02(input):
    most_common = Counter(input.splitlines()).most_common()
    return math.prod(int(x[0]) for x in most_common[-3:])

if __name__ == "__main__":
    input = data.get_input(2026, 1)
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))
