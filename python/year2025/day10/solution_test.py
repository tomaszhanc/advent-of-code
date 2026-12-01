import pytest
from pathlib import Path
from year2025.day10.solution import solve_part_1, solve_part_2

with open(Path(__file__).parent / f"puzzle_input.txt") as f: puzzle_input = f.read()
example_input = """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""

@pytest.mark.parametrize(
    "input, expected",
    [
        (example_input, -2),
        (puzzle_input, -2)
    ]
)
def test_solve_part_1(input, expected):
    assert solve_part_1(input) == expected


@pytest.mark.parametrize(
    "input, expected",
    [
        (example_input, -2),
        (puzzle_input, -2)
    ]
)
def test_solve_part_2(input, expected):
    assert solve_part_2(input) == expected