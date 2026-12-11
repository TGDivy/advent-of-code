from aoc.days.day02 import part1, part2
import pytest


@pytest.mark.parametrize(
    "program, expected",
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1(program: str, expected: int) -> None:
    assert part1(program) == expected


@pytest.mark.parametrize(
    "program, expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2(program: str, expected: int) -> None:
    assert part2(program) == expected
