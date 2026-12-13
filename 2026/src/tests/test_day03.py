from aoc.days.day03 import part1, part2
import pytest

examples_part1 = """1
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

test_inputs_part1 = [
    ("\n".join(example_grid[1:]), int(example_grid[0]))
    for example_grid in (
        example.splitlines() for example in examples_part1.split("\n\n")
    )
]


@pytest.mark.parametrize("grid, expected", test_inputs_part1)
def test_part1(grid: str, expected: int) -> None:
    assert part1(grid) == expected


examples_part2 = """1
#...#
.....
.....
.....
#...#

1
.#...
....#
.....
#....
...#.

1
..#..
.....
#...#
.....
..#..

1
....#..
.......
#......
.......
......#
.......
..#....

6
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

6
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

5
#.###
.##.#
##.##
.#.#.
.##.#

196
#######
#######
#######
#######
#######
#######
#######
"""


test_inputs_part2 = [
    ("\n".join(example_grid[1:]), int(example_grid[0]))
    for example_grid in (
        example.splitlines() for example in examples_part2.split("\n\n")
    )
]


@pytest.mark.parametrize("grid, expected", test_inputs_part2)
def test_part2(grid: str, expected: int) -> None:
    assert part2(grid) == expected
