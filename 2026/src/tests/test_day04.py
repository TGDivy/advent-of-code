from aoc.days.day04 import part1
import pytest


@pytest.mark.parametrize(
    "input, expected",
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("??gbog??", 3),
        ("b??yyg?g", 6),
    ],
)
def test_part1(input, expected):
    assert part1(input) == expected
