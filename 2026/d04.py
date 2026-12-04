from util import data, runner

def _solve(result: str):
    for i in range(1, len(result) + 1):
        ok = True
        for j in range(i):
            colors = set(result[k] for k in range(j, len(result), i) if result[k] != '?')
            if len(colors) > 1:
                ok = False
                break;
        if ok:
            return i
    raise Exception

def solve01(input):
    return sum(_solve(result) for result in input.splitlines())

def solve02(input:str):
    result = input.replace('\r', '').replace('\n', '')
    return _solve(result)

if __name__ == "__main__":
    input = data.get_input(2026, 4)
    runner.run(lambda: solve01(input))
    runner.run(lambda: solve02(input))
