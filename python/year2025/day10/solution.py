from cmath import inf
from functools import reduce
from itertools import combinations
from pathlib import Path
import re

def _parse_input(puzzle_input: str):
    machines = []
    for line in puzzle_input.strip().splitlines():
        diagram = str(re.findall(r"\[(.+?)\]", line)[0])
        buttons = [str(button).split(',') for button in re.findall(r"\((.+?)\)", line)]
        joltage = str(re.findall(r"\{(.+?)\}", line)[0]).split(',')

        # map: ".##." => 0110
        # Keeps as int because bin() transforms it to str
        diagram_bin = int(diagram.replace('.', '0').replace('#', '1'), 2)

        # map: (3) => 0001, (1,3) => 0101, (2,3) => 0011
        # Keeps as int because bin() transforms it to str
        buttons_bin = list(map(
            lambda button: sum(map(lambda b: 1 << (len(diagram) - int(b) - 1), button)),
            buttons
        ))

        machines.append([diagram_bin, buttons_bin, joltage])
    return machines

def solve_part_1(puzzle_input: str) -> int:
    machines =_parse_input(puzzle_input)

    return sum(([find(expected, sequences) for expected, sequences, _ in machines]))



    # grid = create_grid(puzzle_input.strip().splitlines())

    return -1

# 705 too high

def find(expected, sequences: list) -> int:
    for r in range(1, len(sequences)):
        for seq in combinations(sequences, r):
            result = reduce(lambda a, b: int(bin(a).replace('0b','')) + int(bin(b).replace('0b','')), seq)
            if result == expected:
                return r

    raise ValueError('Christmas at risk! Sequence does not exit!')


def solve_part_2(puzzle_input: str) -> int:
    machines =_parse_input(puzzle_input)

    return sum(([find_min_switches(expected, sequences) for _, sequences, expected in machines]))

    return -1


def find_min_switches(expected, sequences: list) -> int:
    expected = int(''.join(expected))
    sequences = list(map(
        lambda a: int(bin(a).replace('0b','')),
        sequences
    ))

    print(f"DEBUG: expected={expected}, sequences={sequences}")  # Add this

    memory = dict({0: 0})

    for target in range(1, expected + 1):
        for num in sequences:
            if num <= target:
                memory[target] = min(1 + memory[target - num], memory.get(target, float('inf')))

    return memory[expected]

    # return dp[expected] if dp[expected] != float('inf') else -1


def find2(expected, sequences: list) -> int:
    expected = int(''.join(expected))
    sequences = list(map(
        lambda a: int(bin(a).replace('0b','')),
        sequences
    ))

    switches = 0
    while expected > 0:
        max_joltage = max(sequences)

        if max_joltage <= expected:
            _s = expected // max_joltage
            expected -= _s * max_joltage
            switches += _s

        sequences.remove(max_joltage)

    return switches

    # for r in range(1, len(sequences)):
    #     for seq in combinations(sequences, r):
    #         result = reduce(lambda a, b: a + b, seq)
    #         if result == expected:
    #             return r

    raise ValueError('Christmas at risk! Sequence does not exit!')


if __name__ == '__main__':
    with open(Path(__file__).parent / f"puzzle_input.txt") as f: puzzle_input = f.read()

    puzzle_input = """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""

    # print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


    # 0001
    # 0101
    # 0010
    # 0011
    # 1010
    # 1100
