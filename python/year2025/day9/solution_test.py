import pytest
from pathlib import Path
from year2025.day9.solution import solve_part_1, solve_part_2

with open(Path(__file__).parent / f"puzzle_input.txt") as f: puzzle_input = f.read()
example_input = """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

@pytest.mark.parametrize(
    "input, expected",
    [
        (example_input, 50),
        (puzzle_input, 4782268188)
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