from aoc.days.day03 import part1
import pytest

examples = """1
#...#
.....
.....
.....
#...#

1
.#..#
.....
.....
.#..#
.....

1
.....
.....
.##..
.##..
.....

1
#.###
.##.#
##.##
.#.#.
.##.#

2
#..#
.##.
.##.
#..#

2
#...#
.....
..#.#
.....
#.#.#

2
#...#..
.......
..#...#
.......
#...#..
.......
..#...#

2
.##..
.##.#
.....
#.##.
..##.

5
#.#.#
.....
#.#.#
.....
#.#.#

30
#####
#####
#####
#####
#####
"""

test_inputs = [
    ("\n".join(example_grid[1:]), int(example_grid[0]))
    for example_grid in (example.splitlines() for example in examples.split("\n\n"))
]


@pytest.mark.parametrize("grid, expected", test_inputs)
def test_part1(grid: str, expected: int) -> None:
    assert part1(grid) == expected
