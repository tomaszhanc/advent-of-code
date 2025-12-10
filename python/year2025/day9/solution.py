from itertools import combinations
from pathlib import Path
from grid import Grid, create_grid, DIRECTIONS, create_grid_from_coords, print_grid


def solve_part_1(puzzle_input: str) -> int:
    red_tiles_locations = [loc.split(',') for loc in puzzle_input.strip().splitlines()]

    max_area = 0
    for pair in combinations(red_tiles_locations, 2):
        (a, b) = pair
        width = abs(int(a[0]) - int(b[0])) + 1
        height = abs(int(a[1]) - int(b[1])) + 1
        max_area = max(max_area, width * height)

    return max_area

def solve_part_2(puzzle_input: str) -> int:
    x = puzzle_input.strip().splitlines()
    # grid = create_grid(puzzle_input.strip().splitlines())

    return -1

if __name__ == '__main__':
    with open(Path(__file__).parent / f"puzzle_input.txt") as f: puzzle_input = f.read()

    puzzle_input = """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

    print(f"Part 1: {solve_part_1(puzzle_input)}")
    # print(f"Part 2: {solve_part_2(puzzle_input)}")